
Hälsostudie – Del 1

Det här projektet undersöker data från en hälsostudie med Python. Analysen görs i [del1.ipynb](del1.ipynb), där kod, figurer och tolkningar samlas. Del 1 lämnas in via GitHub på branchen `del1`.

## Analysens upplägg

1. **Beskrivande statistik.** Beräkna medelvärde, median, minimum och maximum för ålder, vikt, längd, systoliskt blodtryck och kolesterol. Visa datan med minst tre olika typer av grafer.
2. **Simulering.** Beräkna den observerade sjukdomsandelen och använd den som sannolikhet för att simulera 1 000 personer med NumPy. Jämför den simulerade andelen med den observerade.
3. **Konfidensintervall.** Uppskatta osäkerheten kring medelvärdet för systoliskt blodtryck.
4. **Hypotesprövning.** Undersök om rökare har högre genomsnittligt systoliskt blodtryck än icke-rökare och tolka resultatet i notebooken.

## Data

[health_study_dataset.csv](data/health_study_dataset.csv) innehåller uppgifter om deltagarnas ålder, kön, längd, vikt, systoliska blodtryck, kolesterol, rökvanor och sjukdomsstatus. Notebooken läser CSV-filen med en relativ sökväg från projektmappen.

## Kör notebooken

Projektet använder **Python 3.13.17**. Kör följande i bash från projektmappen. Använd en befintlig `.venv` om du redan har skapat den.

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m jupyter notebook

Öppna `del1.ipynb`, välj projektets `.venv` som kernel och kör **Restart & Run All**. Beroendena finns i [requirements.txt](requirements.txt). Använd ett fast slumpfrö i simuleringen så att resultatet går att återskapa.
