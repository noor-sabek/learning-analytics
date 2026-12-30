# How to run — Learning Analytics

Two ways to run this: as a simple script, or as a notebook.
You need **Python 3**.

## Way 1 — The script (simplest)

Step 1 — open a terminal in this folder:

```bash
cd learning-analytics
```

Step 2 — install the two libraries (one time only):

```bash
pip install pandas matplotlib
```

Step 3 — run:

```bash
python3 analysis.py
```

You will see the findings printed (averages by prep course, parental
education, lunch type, correlations), and three charts will be saved
into the `charts/` folder.

## Way 2 — The notebook

Step 1 — install Jupyter (one time only):

```bash
pip install jupyter
```

Step 2 — start it:

```bash
jupyter notebook analysis.ipynb
```

Step 3 — in the page that opens, choose **Run → Run All Cells**.

You can also upload `analysis.ipynb` together with the `data/` folder
to Google Colab and run it there — no installs needed.

## What you should see

- 1,000 students, no missing values
- Prep course completed: average ≈ 72.7, vs ≈ 65.0 without
- Three charts in `charts/`
