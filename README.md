# Projekt końcowy ZUM 2026/2027

To repozytorium rozwijasz przez cały semestr. Górna część tego pliku mówi, jak pracować. Dolna część to dokumentacja Twojego projektu, którą uzupełniasz w kolejnych zadaniach.

## Jak pracować z tym repozytorium

### Co robisz

Przeprowadzasz jeden wiarygodny eksperyment nadzorowanej klasyfikacji jednolabelowej. Każdy przykład ma dokładnie jedną klasę docelową. Pracujesz na tekście, obrazie, audio albo danych multimodalnych. Projekt jest indywidualny.

Projekt ma trzy poziomy:
1. **Poziom A. Punkt odniesienia.** Prosty, sensowny baseline.
2. **Poziom B. Podejście pretrained.** Co najmniej jedno podejście pretrained. Dobrym pierwszym krokiem jest zamrożony encoder i prosty klasyfikator. Fine tuning nie jest obowiązkowy.
3. **Poziom C. Jedno uzasadnione rozszerzenie.** Odpowiada na to samo pytanie projektu i nie zmienia zmiennej docelowej ani problemu klasyfikacyjnego.

Pełne zasady są w pliku [PROJECT_RULES.md](PROJECT_RULES.md). Przeczytaj je przed zgłoszeniem tematu.

### Od czego zacząć

1. Utwórz własne repozytorium z tego szablonu: wybierz „Use this template”, a następnie „Create a new repository”.
2. Nazwij repozytorium `ZUM_2026_ImięNazwisko`.
3. Repozytorium może być publiczne albo prywatne. Jeśli jest prywatne, dodaj konto prowadzącej wskazane na platformie kursu. Jeśli Twoje dane zawierają informacje osobowe albo wrażliwe, przeczytaj najpierw zasadę o prywatności w [zasadach projektu](PROJECT_RULES.md).
4. Przeczytaj [instrukcję zgłoszenia tematu](assignments/00_topic_submission.md) i zgłoś temat.

### Kolejność i terminy

Wszystkie terminy przypadają w niedzielę o godzinie 23:59. Wszystko oddajesz na platformie kursu.

| Etap | Instrukcja | Termin | Punkty | Co oddajesz |
|---|---|---|---|---|
| Zgłoszenie tematu | [00_topic_submission.md](assignments/00_topic_submission.md) | 21 października 2026 | 0, obowiązkowe | wypełniony szablon zgłoszenia |
| Zadanie 1 | [01_data_and_protocol.md](assignments/01_data_and_protocol.md) | 8 listopada 2026 | 15 | link do repozytorium i tag `task-1` |
| Akceptacja artykułu spoza listy | [scientific_paper_review.md](assignments/scientific_paper_review.md) | 22 listopada 2026 | 0, obowiązkowe dla źródeł spoza listy | pełny opis bibliograficzny oraz DOI albo oficjalny link |
| Zadanie 2 | [02_baseline.md](assignments/02_baseline.md) | 29 listopada 2026 | 15 | link i tag `task-2` |
| Artykuł naukowy | [scientific_paper_review.md](assignments/scientific_paper_review.md) | 6 grudnia 2026 | 10, poza projektem | plik PDF albo Markdown |
| Zadanie 3 | [03_pretrained.md](assignments/03_pretrained.md) | 20 grudnia 2026 | 20 | link i tag `task-3` |
| Zadanie 4 | [04_extension.md](assignments/04_extension.md) | 17 stycznia 2027 | 20 | link i tag `task-4` |
| Zadanie 5 | [05_final_evaluation.md](assignments/05_final_evaluation.md) | 31 stycznia 2027 | 30 | link oraz tagi `final-freeze` i `task-5` |

Projekt jest wart 100 punktów. Artykuł jest osobnym zadaniem za 10 punktów.

### Final test w skrócie

1. Final test wydzielasz w Zadaniu 1 i od razu go zamrażasz.
2. Do końca Zadania 4 nie uruchamiasz na nim żadnego modelu. Wszystkie porównania i wybór systemu robisz na validation.
3. W Zadaniu 5 wybierasz dokładnie jeden finalny system, zapisujesz go w `final_system.md` i tworzysz tag `final-freeze`.
4. Nie trenujesz systemu ponownie na `train + validation` ani na żadnym większym zbiorze.
5. Dopiero potem uruchamiasz final test, jeden raz, tylko dla tego systemu. Wynik testu nie może zmienić systemu.

Szczegóły są w [zasadach projektu](PROJECT_RULES.md), w części „Zasady final test”.

### Tagi Git

Każde oddanie wskazuje commit oznaczony tagiem. Oceniamy stan repozytorium z tego commita.

```bash
git add .
git commit -m "Zadanie 1: protokół i podział danych"
git tag -a task-1 -m "Zadanie 1"
git push origin main
git push origin task-1
```

Polecenie `git ls-remote --tags origin` pokazuje, czy tag jest już na GitHub. Tag możesz też utworzyć na stronie GitHub w zakładce Releases. Nie przesuwaj i nie usuwaj tagów po oddaniu.

### Gdzie co zapisujesz

| Miejsce | Co tam trafia |
|---|---|
| `README.md`, część dolna | dokumentacja projektu |
| `notebooks/` | notebooki kolejnych etapów |
| `src/` | kod wspólny dla notebooków (opcjonalnie) |
| `splits/` | identyfikatory przykładów train, validation i final test ([opis formatu](splits/README.md)) |
| `results/` | metryki i predykcje na validation, dziennik eksperymentów, wynik final test (dopiero po `final-freeze`); [opis układu](results/README.md) |
| `final_system.md` | zapis finalnego systemu (Zadanie 5); [szablon](templates/final_system_template.md) |
| `data/sample/` | mała próbka danych, jeśli licencja i zasady prywatności na to pozwalają |
| `templates/` | szablony do skopiowania |

### Czego nie wrzucasz

* pełnych zbiorów danych;
* dużych wag modeli i checkpointów (przechowujesz je poza repozytorium i opisujesz, gdzie są);
* danych, próbek ani identyfikatorów umożliwiających identyfikację osób;
* haseł, tokenów i kluczy API;
* plików tymczasowych środowiska.

Plik `.gitignore` blokuje typowe przypadki, ale to Ty odpowiadasz za zawartość repozytorium.

### Jak oceniamy

Liczy się poprawność metodologiczna, uzasadnienie decyzji i jakość analizy. Wysokość wyniku nie jest sama w sobie kryterium. Projekt z niższym F1, wykonany poprawnie i dobrze przeanalizowany, może dostać więcej punktów niż projekt z bardzo wysokim wynikiem uzyskanym przy wycieku danych. Kryteria każdego zadania są w jego instrukcji, a rubryka ogólna w [zasadach projektu](PROJECT_RULES.md).

---

# Dokumentacja projektu

Uzupełniaj sekcje w zadaniach podanych w nawiasach. Zastępuj teksty w nawiasach kwadratowych.

## Informacje ogólne

* Tytuł: Klasyfikacja produktów modowych ze zbioru Fashion MNIST przy użyciu sieci konwolucyjnych oraz modeli typu pretrained.
* Autor: Krzysztof Kamiński
* Modalność: Obraz $28 \times 28 \times 1$ (2D, skala szarości)
* Problem klasyfikacji: Klasą jest kategoria produktu odzieżowego widocznego na zdjęciu, w sumie jest 10 rozłącznych klas.

## Problem i pytanie eksperymentalne (Zadanie 1)

Jakie są ograniczenia adaptacji modelu MobileNetV3-Small do monochromatycznych, schematycznych kształtów odzieży i jak bardzo mechanizmy uwagowe lub głębokie sploty przewyższają losowy baseline DummyClassifier w takim zadaniu?

## Dane i licencja (Zadanie 1)

Dane pochodzą z datasetów biblioteki keras - https://keras.io/api/datasets/fashion_mnist/, oryginalnie z *Xiao, Han; Rasul, Kashif; Vollgraf, Roland (2017-09-15). "Fashion-MNIST: a Novel Image Dataset for Benchmarking Machine Learning Algorithms"*. W związku z tym pobrane zostaną za pomocą API biblioteki Keras.
Udostępnione są na Licencji MIT (The copyright for Fashion-MNIST is held by Zalando SE. Fashion-MNIST is licensed under the [MIT license](https://github.com/zalandoresearch/fashion-mnist/blob/master/LICENSE)).
Zbiór zawiera $70$ tys. próbek w postaci obrazów $28 \times 28 \times 1$.
Klasą jest kategoria produktu odzieżowego widocznego na zdjęciu, w sumie jest 10 rozłącznych i równolicznych klas oznaczonych następująco

| Label | Description |
| ----- | ----------- |
| 0     | T-shirt/top |
| 1     | Trouser     |
| 2     | Pullover    |
| 3     | Dress       |
| 4     | Coat        |
| 5     | Sandal      |
| 6     | Shirt       |
| 7     | Sneaker     |
| 8     | Bag         |
| 9     | Ankle boot  |

![Próbka](data/image.png)

**Ograniczenia**
Obrazy są niskiej rozdzielczości i w skali szarości, przy czym kazdy produk złapany jest tylko w jednym kadrze.
Niektóre pary klas naturalnie są bardziej podobne niz inne  (trudniej odrónić sandał od sneakersa niz od t-shirtu).
Nie są znane zadne znaczące ograniczenia obliczeniowe, dostępu, dystrybucji etc. 
Przetwarzane dane nie są tez osobowe czy wrazliwe.

## Protokół (Zadanie 1)

* Jednostka generalizacji: Pojedynczy produkt odzieżowy przedstawiony na ustandaryzowanym zdjęciu (kadr przedstawiający jeden element garderoby na czarnym tle).
* Podział: $50$ tys. na zbiór treningowy, $10$ tys. na walidacyjny (podział stratyfikowany z kerasowego zbioru treningowego z $60$ tys. próbek) oraz $10$ tys. na testowy.
Losowanie warstwowe zapewnia zachowanie równoliczności klas.
* Metryka główna i pomocnicze: Główną metryką będzie F-miara, bo klasy są zbalansowane, ale metryka mocniej karze słabe wyniki na trudnych klasach. Metrykami pomocniczymi będą dokładność i F-miara per klasa oraz macierz omyłek, które pomogą wykryć dysproporcje w błędach I i II rodzaju.
* W ramach baseline'u uzyty zostanie DummyClassifier z $F\approx 0.10$.
* Seed: $35258$ uzyty jako hash-seed pythona oraz seed bibliotek random, numpy i keras.


| Zbiór | Liczba przykładów | Liczba niezależnych jednostek |
|---|---|---|
| train | $50$ tys. | $50$ tys. |
| validation | $10$ tys. | $10$ tys. |
| final test | $10$ tys. | $10$ tys. |

## Wyniki (Zadania 2 do 5)

Wyniki na validation:

| Podejście | Zadanie | Metryka główna | Metryki pomocnicze | Czas i sprzęt | Uwagi |
|---|---|---|---|---|---|
| Trivial baseline | 2 | | | | |
| Baseline | 2 | | | | |
| Podejście pretrained | 3 | | | | |
| Rozszerzenie | 4 | | | | |

Wynik na final test, wyłącznie dla finalnego systemu i dopiero po utworzeniu tagu `final-freeze`:

| System | Metryka główna | Metryki pomocnicze |
|---|---|---|
| [nazwa z `final_system.md`] | | |

## Finalny system (Zadanie 5)

Pełny zapis jest w `final_system.md`. [Krótkie uzasadnienie wyboru na podstawie validation.]

## Reprodukcja

Python >= 3.13

Projekt powstał przy uzyciu `uv`.
Więcej informacji o pakiecie: https://docs.astral.sh/uv/getting-started/installation/

Aby zainstalować wymagane pakiety:

```zsh
uv pip install -r requirements.txt
```

Notebooki nalezy uruchamiać w kolejności ich numerowania:
1. `01_data_and_protocol.ipynb` [ok. 90s]
2. `02_baseline.ipynb` [ok. 70s]
<!-- [Wersja Pythona, instalacja środowiska, pobranie danych, kolejność uruchamiania notebooków albo skryptów, sprzęt, przybliżony czas.] -->

Do projektu wykorzystano MacBooka Air (2020) z czipem Apple M1.

## Ograniczenia

### Ograniczenia danych

Obrazy są niskiej rozdzielczości i w skali szarości, przy czym kazdy produk złapany jest tylko w jednym kadrze.
Niektóre pary klas naturalnie są bardziej podobne niz inne  (trudniej odrónić sandał od sneakersa niz od t-shirtu).
Nie jest możliwe w pełni potwierdzenie niezależności poszczególnych produktów.

Nie są znane zadne znaczące ograniczenia obliczeniowe, dostępu, dystrybucji etc. 
Przetwarzane dane nie są tez osobowe czy wrazliwe.

<!-- [Ograniczenia danych, protokołu i wyników. Czego wynik nie dowodzi.] -->

## Dziennik zmian

| Data | Zadanie | Co zmieniono i dlaczego |
|---|---|---|
| 27.11.2026 | 1 | Uwzględniono brak możliwości potwierdzenia niezależności poszczególnych produktów w sekcji [Ograniczenia danych](#ograniczenia-danych),  jednoznacznie rozróżniono identyfikatory pochodzące z oryginalnych zbiorów treningowego i testowego oraz uzupełnićono analizę podobnych obrazów pomiędzy końcowymi zbiorami train, validation i final test zgodnie z zaleceniami prowadzącej po oddaniu zadania. Commit z nowymi  indeksami został otagowany jako `task-1-correction`.   |

## Licencja projektu

Kod projektu jest udostępniony na licencji MIT.

Zbiór danych Fashion-MNIST: prawa autorskie należą do Zalando SE, licencja MIT
(https://github.com/zalandoresearch/fashion-mnist/blob/master/LICENSE).