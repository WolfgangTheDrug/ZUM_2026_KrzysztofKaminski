# Dziennik eksperymentów

<!-- Skopiuj ten plik do `results/experiment_log.md`. Dopisuj jeden wpis na każdy eksperyment, którego wynik raportujesz. W Zadaniach 2 do 4 wpisy dotyczą wyłącznie validation. -->

## Trivial Baseline

* Data: 27.11.2026 r.
* Zadanie: 2
* Poziom (A, B albo C): A
* Cel albo hipoteza: Budowa prostego punktu odniesienia za pomocą `DummyClassifier` z użyciem dwóch strategii losowania klasy:`'most_frequent'` i `'uniform'`:
  *  `'most_frequent'` przewiduje tylko jedną klasę dla każdej obserwacji. Biorąc pod uwagę równoważność klas, spodziewamy się, że dokładność ≈ 0.1 oraz, że dla tej klasy: czułośc = 1, precyzja = 0.1, F1 ≈ 2\*0.1*1/(0.1+1) = 0.18. Dla pozostałych klas będziemy oczekiwali, że F1 = 0. Makro-F1 to średnia F1 dla wszystkich klas, czyli ≈ 0.18/10 = 0.018.
  * `'uniform'` przewiduje klasy losowo z rozkładu jednostajnego, tzn. 0.1 dla każdej klasy. Stąd też wszystkie statystyki powinny być ≈ 0.1
* Reprezentacja i preprocessing: wszystkie dane są typu 1-, 2- lub 3-wymiarowego `np.ndarray(dtype[uint8])`. W ramach preprocessingu użyto jedynie `np.reshape` na potrzeby klasyfikatora.  
* Model i hiperparametry: `sklearn.dummykeras.DummyClassifier(strategy=strategy, random_state=SEED)`
* Co jest zamrożone, a co trenowane: zamrożone dane testowe, trenowanie odbywa się na danych train, validacja na danych val.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): --
* Seed: 35258
* Wynik na validation (metryka główna i pomocnicze): 
  * `DummyClassifier` dla `strategy='most_frequent'`
  	- Dokładność: 0.100
  	- F1 (makro): 0.018
  	- F1 per klasa
  		- Klasa 0: 0.182
  		- Klasa 1: 0.000
  		- Klasa 2: 0.000
  		- Klasa 3: 0.000
  		- Klasa 4: 0.000
  		- Klasa 5: 0.000
  		- Klasa 6: 0.000
  		- Klasa 7: 0.000
  		- Klasa 8: 0.000
  		- Klasa 9: 0.000
  - `DummyClassifier` dla `strategy='uniform'`
    - Dokładność: 0.104
    - F1 (makro): 0.104
    - F1 per klasa
        - Klasa 0: 0.099
        - Klasa 1: 0.117
        - Klasa 2: 0.094
        - Klasa 3: 0.107
        - Klasa 4: 0.099
        - Klasa 5: 0.101
        - Klasa 6: 0.107
        - Klasa 7: 0.091
        - Klasa 8: 0.111
        - Klasa 9: 0.115
* Koszt (sprzęt, czas, pamięć peak | retained): czip Apple M1; 
  * `strategy='most_frequent'`: 0.049s, 1.330MB | 0.040MB
  * `strategy='uniform'`: 0.004s, 1.291MB | 0.001MB
* Pliki z wynikami w `results/`: `01_trivial_baseline/DummyClassifier_result_[most_frequent|uniform].[csv|json|png]`
* Commit: `task-2`
* Wnioski: W zależności od przyjętej strategii, `DummyClassifier` produkuje przewidywalne wyniki obranych metryk. Warto podkreślić, że obie strategie klasyfikacji dają dokładność ok. 10%, jednak znacząco różnią się F-miarą (makro), co uwidocznia sens wybrania F-miary jako głównej metryki w tym projekcie.


## Reasonable Baseline

* Data: 28.11.2026 r.
* Zadanie: 2
* Poziom (A, B albo C): A
* Cel albo hipoteza: Budowa prostego punktu odniesienia za pomocą `LogisticRegression`
* Reprezentacja i preprocessing: ten same reshape, co w [Trivial Baseline](#trivial-baseline) + normalizacja wartości cech [0, 255]->[0, 1]
* Model i hiperparametry: `sklearn.linear_model.LogisticRegression(max_iter=1000, random_state=SEED)`
* Co jest zamrożone, a co trenowane: zamrożone dane testowe, trenowanie odbywa się na danych train, validacja na danych val.
* Sposób wyboru hiperparametrów (na validation albo walidacją krzyżową w obrębie train): --
* Seed: 35258
* Wynik na validation (metryka główna i pomocnicze):
    * Dokładność: 0.853
    * F1 (makro): 0.853
    * F1 per klasa: 
      * Klasa 0: 0.809
      * Klasa 1: 0.965
      * Klasa 2: 0.747
      * Klasa 3: 0.867
      * Klasa 4: 0.769
      * Klasa 5: 0.941
      * Klasa 6: 0.624
      * Klasa 7: 0.92
      * Klasa 8: 0.944
      * Klasa 9: 0.943
* Koszt (sprzęt, czas, pamięć peak | retained): Apple M1, 57.941s, 10.650MB | 0.078MB
* Pliki z wynikami w `results/`:`01_trivial_baseline/LogisticRegression_result.[csv|json|png]`
* Commit: task-2
* Wnioski: Model regresji logistycznej radzi sobie z zadaniem znacznie lepiej od `DummyClassifier`. W majgorszym wypadku klasa **Shirt** ma najmniejszy odsetek TP (ok. 61%), zaś najlepiej wypada pod tym względem klasa **Trouser** (ok. 96%). Klasa **Shirt** najczęściej jest mylona z klasami **T-shirt/top** (14%), **Pullover** (11%) i **Coat** (9%). Widać zatem, że model jest w stanie wykryć podobieństwa, ale nie jest w stanie określić o którą dokładnie górną część garderoby chodzi. Podobnie sytuacja ma się z butami, choć efekt ten jest mniej zauważalnych.