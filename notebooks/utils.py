from collections import Counter
from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any, Callable, Iterable
from matplotlib import pyplot as plt
from matplotlib import figure as fig
import numpy as np
import numpy.typing as npt
import tensorflow as tf
from sklearn.metrics import f1_score, accuracy_score, ConfusionMatrixDisplay
from IPython.display import display
from pprint import pprint

@dataclass
class Point:
    X: npt.NDArray[np.uint8]
    y: npt.NDArray[np.uint8]

    def __iter__(self): return iter((self.X, self.y))

@dataclass
class DataRetriever:
    """Manager tablic na potrzeby projektu
    """

    _train_ids: npt.NDArray[np.uint16]
    _validation_ids: npt.NDArray[np.uint16]
    _X_full: npt.NDArray[np.uint8] = field(init = False)
    _y_full: npt.NDArray[np.uint8] = field(init = False)
    _X_test: npt.NDArray[np.uint8] = field(init = False)
    _y_test: npt.NDArray[np.uint8] = field(init = False)

    def __post_init__(self):
        (self._X_full, self._y_full), (self._X_test, self._y_test) = tf.keras.datasets.fashion_mnist.load_data()

    @classmethod
    def auto(cls, splits_dir_name: str = "../splits", train_name: str = "train_ids.csv", validation_name: str = "validation_ids.csv"):
        splits_path: Path = Path(splits_dir_name)
        
        train_ids: npt.NDArray[np.uint16] = np.loadtxt(splits_path / train_name, dtype=np.uint16, delimiter=",", skiprows=1)
        validation_ids: npt.NDArray[np.uint16] = np.loadtxt(splits_path / validation_name, dtype=np.uint16, delimiter=",", skiprows=1)

        return cls(train_ids, validation_ids)

    @staticmethod
    def save_result_arr(
        ids: npt.NDArray[np.uint16], 
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8],
        result_dir_name: str,
        result_file_name: str = "result"
    ) -> None:
        target_file: Path = (Path("../results") / result_dir_name / result_file_name).with_suffix(".csv")
        arr = np.stack((ids, y_val, y_pred), axis=1)
        np.savetxt(target_file, arr, fmt="%d", delimiter=",", header="id,expected,predicted")

    @staticmethod
    def save_metrics(metrics: dict, 
        result_dir_name: str,
        result_file_name: str = "result"
    ) -> None:
        target_file: Path = (Path("../results") / result_dir_name / result_file_name).with_suffix(".json")
        with open(target_file, "w", encoding="utf-8") as f:
            json.dump(metrics, f, indent=4, ensure_ascii=False)
    
    @staticmethod
    def save_figure(fig: fig.Figure, 
        result_dir_name: str,
        result_file_name: str = "result"
    ) -> None:
        target_file: Path = (Path("../results") / result_dir_name / result_file_name).with_suffix(".png")
        fig.savefig(target_file)
        plt.close(fig)

    @property
    def train_ids(self) -> npt.NDArray[np.uint16]:
        return self._train_ids
    
    @property
    def validation_ids(self) -> npt.NDArray[np.uint16]:
        return self._validation_ids
    
    @property
    def train(self) -> Point:
        return Point(self._X_full[self._train_ids], self._y_full[self._train_ids])

    @property
    def validation(self) -> Point:
        return Point(self._X_full[self._validation_ids], self._y_full[self._validation_ids])

    @property
    def test(self) -> Point:
        return Point(self._X_test, self._y_test)

class ModelEvaluator:
    """Customowa klasa do jednorodnego formatowania wyników trenowanych modeli
    """

    @staticmethod
    def evaluate(
        validation_ids: npt.NDArray[np.uint16], 
        X_val: npt.NDArray[np.uint8], 
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8],
        probs: npt.NDArray[np.float64],
        result_dir_name: str,
        model_name: str,
        **model_name_kw,
    ) -> None:
        """Automatycznie tworzy 
        - słownik metryk z założeń projektu, 
        - macierz pomyłek oraz 
        - listuje idx, oczekiwaną etykietę i przewidzianą etykietę, 

        po czym 
        - wyświetla je i 
        - zapisuje w odpowiednich formatach w folderze `results`.
        """
        CLASSES: list[str] = ["T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
           "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot"]
        metrics: dict[str, float | dict[str, float]] = ModelEvaluator._get_metrics(y_val, y_pred)
        confusion_matrix: fig.Figure = ModelEvaluator._get_confusion_matrix(y_val, y_pred)

        ModelEvaluator._handle_results(validation_ids, y_val, y_pred, metrics, confusion_matrix, result_dir_name, model_name, **model_name_kw)
        ModelEvaluator._show_mistakes(X_val, y_val, y_pred, probs, CLASSES)


    @staticmethod
    def _show_mistakes(
        X_val: npt.NDArray[np.uint8], 
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8],
        probs: npt.NDArray[np.float64], 
        class_names: list[str], 
        n_ref: int=4
    ) -> None:
        selected: dict[str, int] = ModelEvaluator._select_mistakes(y_val, probs, class_names)
        for label, i in selected.items():
            figure: fig.Figure = ModelEvaluator._get_mistake(X_val, y_val, y_pred, probs, f"{label} (ID: {i})", class_names, i, n_ref)
            display(figure)

    @staticmethod
    def _get_mistake(
        X_val: npt.NDArray[np.uint8], 
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8],
        probs: npt.NDArray[np.float64], 
        title: str,
        class_names: list[str], 
        i: int, 
        n_ref: int=4
    ) -> fig.Figure:
        fig, ax = plt.subplots(3, n_ref + 1, figsize=(2 * (n_ref + 1), 6))
        for a in ax.ravel():
            a.axis("off")

        ax[0, 0].imshow(X_val[i].reshape(28, 28), cmap="gray")
        top3 = np.argsort(-probs[i])[:3]
        ax[0, 0].set_title("\n".join(f"{class_names[c]}: {probs[i, c]:.2f}" for c in top3), fontsize=8)
        ax[0, 1].text(0, 0.5, f"true: {class_names[y_val[i]]}\npred: {class_names[y_pred[i]]}", fontsize=10)

        for row, cls in [(1, y_val[i]), (2, y_pred[i])]:
            ax[row, 0].text(0, 0.5, f"{'true' if row == 1 else 'pred'}:\n{class_names[cls]}", fontsize=9)
            ref_idx = np.where((y_val == cls) & (np.arange(len(y_val)) != i))[0][:n_ref]
            for k, j in enumerate(ref_idx):
                ax[row, k + 1].imshow(X_val[j].reshape(28, 28), cmap="gray")

        fig.suptitle(title, fontsize=12, fontweight="bold")
        plt.tight_layout()
        return fig

    @staticmethod
    def _select_mistakes(
        y_val: npt.NDArray[np.uint8], 
        probs: npt.NDArray[np.float64], 
        class_names: list[str]
    ) -> dict[str, int]:
        y_pred: npt.NDArray[np.uint8] = probs.argmax(axis=1)
        conf: npt.NDArray[np.uint8] = probs.max(axis=1)
        wrong: npt.NDArray[np.uint8] = np.where(y_pred != y_val)[0]

        pairs: list = Counter(zip(y_val[wrong], y_pred[wrong])).most_common(5)
        
        print(
            f"Najczęściej mylone etykiety:\n{f"\n".join(f"{class_names[p[0][0]]} i {class_names[p[0][1]]} ({p[1]})" for p in pairs )}"
        ) 

        (t, p), _ = pairs[0]
        pair_idx = wrong[(y_val[wrong] == t) & (y_pred[wrong] == p)]
        pair_idx = pair_idx[np.argsort(-conf[pair_idx])]

        selected = {
            "Najczęstsza pomyłka, gdzie model jest bardzo pewny": pair_idx[0],
            "Najczęstsza pomyłka, przypadek typowy": pair_idx[len(pair_idx) // 2],
            "Największa pewność przy pomyłce": wrong[np.argmax(conf[wrong])],
            "Najmniejsza pewność przy pomyłce": wrong[np.argmin(conf[wrong])]
        }
        return selected

    @staticmethod
    def _handle_results(
            validation_ids: npt.NDArray[np.uint16], 
            y_val: npt.NDArray[np.uint8], 
            y_pred: npt.NDArray[np.uint8],
            metrics: dict[str, float | dict[str, float]],
            confusion_matrix: fig.Figure,
            result_dir_name: str,
            model_name: str,
            **model_name_kw,
        ) -> None:
        """Wrapper dla ResultManagera
        """
        title: str = model_name if not model_name_kw else f"{model_name} dla {", ".join(f"{k}={v}" for k, v in model_name_kw.items())}"
        result_file_name: str = f"{model_name}_result_{"_".join(v for v in model_name_kw.values())}"
        results: ResultManager = ResultManager(title, result_dir_name, result_file_name)
        results.save_and_print(validation_ids, y_val, y_pred, metrics, confusion_matrix)
        

    @staticmethod
    def _get_metrics(
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8]
    ) -> dict:
        getters: list[Callable] = [ModelEvaluator._get_f1_macro_for_metrics, ModelEvaluator._get_accuracy_for_metrics, ModelEvaluator._get_f1_per_class_for_metrics]
        metrics: dict = {}
        for getter in getters:
            metrics |= getter(y_val, y_pred)
        return metrics

    @staticmethod
    def _get_f1_macro_for_metrics(
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8]
    ) -> dict[str, float]:
        return ModelEvaluator._get_score_for_metrics(y_val, y_pred, "F1 (makro)", ModelEvaluator._get_f1_macro)


    @staticmethod
    def _get_f1_macro(y_val: npt.NDArray[np.uint8], y_pred: npt.NDArray[np.uint8]) -> float:
        return ModelEvaluator._get_score(y_val, y_pred, f1_score, **{"average": "macro", "zero_division": 0})

    @staticmethod 
    def _get_accuracy_for_metrics(y_val: npt.NDArray[np.uint8], y_pred: npt.NDArray[np.uint8]) -> dict[str, float]:
        return ModelEvaluator._get_score_for_metrics(y_val, y_pred, "Dokładność", ModelEvaluator._get_accuracy)

    @staticmethod
    def _get_accuracy(y_val: npt.NDArray[np.uint8], y_pred: npt.NDArray[np.uint8]) -> float:
        return ModelEvaluator._get_score(y_val, y_pred, accuracy_score)

    @staticmethod
    def _get_f1_per_class_for_metrics(y_val: npt.NDArray[np.uint8], y_pred: npt.NDArray[np.uint8]) -> dict[str, dict[str, float]]:
        return ModelEvaluator._get_score_for_metrics(y_val, y_pred, "F1 per klasa", ModelEvaluator._get_f1_per_class)
    
    @staticmethod
    def _get_f1_per_class(y_val: npt.NDArray[np.uint8], y_pred: npt.NDArray[np.uint8]) -> list[float]:
        return ModelEvaluator._get_score(y_val, y_pred, f1_score, **{"average": None, "zero_division": 0})

    @staticmethod
    def _get_score_for_metrics(
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8], 
        key_name: str,
        fn: Callable[[npt.NDArray[np.uint8], npt.NDArray[np.uint8]], float | list[float]],
    ) -> dict[str, float | dict[str, float]]:
        score: float | list[float] = fn(y_val, y_pred)
        value = {f"Klasa {i}": score[i] for i in range(len(score))} if isinstance(score, list) else score
        return {key_name: value}

    @staticmethod
    def _get_score(
        y_val: npt.NDArray[np.uint8],
        y_pred: npt.NDArray[np.uint8],
        scorer: Callable[..., float | np.ndarray],
        **sc_kw: dict
    ) -> float | list[float]:
        score: Any = scorer(y_val, y_pred, **sc_kw)
        if isinstance(score, Iterable):
            return [ModelEvaluator._rf(s) for s in score]
        return ModelEvaluator._rf(score)

    @staticmethod
    def _rf(score: np.float16):
        DECIMAL_PLACES: int = 3
        return round(float(score), DECIMAL_PLACES)

    @staticmethod
    def _get_confusion_matrix(
        y_val: npt.NDArray[np.uint8], 
        y_pred: npt.NDArray[np.uint8]
    ) -> fig.Figure:
        figure: fig.Figure = ConfusionMatrixDisplay.from_predictions(y_val, y_pred, 
            normalize="true", 
            values_format=".3f", 
            im_kw={"vmin": 0, "vmax": 1}
        ).figure_
        figure.set_size_inches(10, 8)
        return figure

class ResultManager:
    """Klasa do interakcji wyników modelu z folderem `results` i wyświetlania ich w .ipynb
    """
    RESULTS_DIR_NAME: str = "../results"
    _title: str
    _target: Path

    def __init__(self, 
                 title: str, 
                 result_dir_name: str, 
                 result_file_name: str = "result"
        ) -> None:
        self._title = title
        self._target = Path(self.RESULTS_DIR_NAME) / result_dir_name / result_file_name

    def save_and_print(self, 
             ids: npt.NDArray[np.uint16], 
             y_val: npt.NDArray[np.uint8], 
             y_pred: npt.NDArray[np.uint8],
             metrics: dict,
             figure: fig.Figure
        ) -> None:
        print(self._title)
        self._save_and_print_arrays(ids, y_val, y_pred)
        self._save_and_print_metrics(metrics)
        self._save_and_print_fig(figure)

    def _save_and_print_arrays(self,
             ids: npt.NDArray[np.uint16], 
             y_val: npt.NDArray[np.uint8], 
             y_pred: npt.NDArray[np.uint8]
        ) -> None:
        arr = self._get_arr(ids, y_val, y_pred)
        self._save_arr(arr)
        self._print_arr(arr)

    def _save_and_print_metrics(self, metrics: dict) -> None:
        self._save_metrics(metrics)
        self._print_metrics(metrics)

    def _save_and_print_fig(self, figure: fig.Figure) -> None:
        self._save_fig(figure)
        self._print_fig(figure)

    def _print_arr(self, arr: npt.NDArray[np.uint8 | np.uint16]) -> None:
        pprint(arr)

    def _print_metrics(self, metrics: dict,) -> None:
        pprint(metrics)

    def _print_fig(self, figure: fig.Figure) -> None:
        display(figure)
        plt.close(figure)

    def _save_arr(self, arr: npt.NDArray[np.uint8 | np.uint16]) -> None:
        target_file: Path = self._get_target_file(".csv")
        np.savetxt(target_file, arr, fmt="%d", delimiter=",", header="id,expected,predicted")

    def _save_metrics(self, metrics: dict) -> None:
        target_file: Path = self._get_target_file(".json")
        with open(target_file, "w", encoding="utf-8") as f:
            json.dump(metrics, f, indent=4, ensure_ascii=False)

    def _save_fig(self, figure: fig.Figure) -> None:
        target_file: Path = self._get_target_file(".png")
        figure.savefig(target_file)
        

    def _get_arr(self, 
                 ids: npt.NDArray[np.uint16], 
                 y_val: npt.NDArray[np.uint8], 
                 y_pred: npt.NDArray[np.uint8]
        ) -> npt.NDArray[np.uint8 | np.uint16]:
        return np.stack((ids, y_val, y_pred), axis=1)
    
    def _get_target_file(self, suffix: str) -> Path:
        return self._target.with_suffix(suffix)
        