# Identifying Cancer Type from Gene Activity

Can gene activity patterns be used to identify a tumor's type?

## Data

The [Gene Expression Cancer RNA-Seq](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq) dataset from the UCI Machine Learning Repository: 801 tumor samples with activity levels for 20,531 genes.

| Label | Cancer type | Samples |
|---|---|---|
| BRCA | Breast | 300 |
| KIRC | Kidney | 146 |
| LUAD | Lung | 141 |
| PRAD | Prostate | 136 |
| COAD | Colon | 78 |

## Method

1. Used PCA to reduce the genes to two components and plot the samples.
2. Split the data into 80% for training and 20% for testing, keeping a similar mix of cancer types in each.
3. Trained a logistic regression model on all genes and tested it on the held-out samples.

## Results

The PCA plot shows kidney and prostate tumors forming largely separate groups, while breast, lung and colon tumors sit closer together.

![PCA plot](pca.png)

The model correctly identified **160 of 161 test tumors (99.4%)**. Its one mistake was a lung tumor predicted as breast cancer. Training accuracy was 100%.

![Confusion matrix](confusion_matrix.png)

## Limitations

- Results come from one train/test split of one dataset, so performance on other data is unknown.
- The model only chooses among five cancer types and cannot recognize healthy tissue or other cancers.
- Gene names are anonymized, so the results can't be linked to specific genes.
- This is a learning project, not a diagnostic tool.

## How to run

1. Install the libraries: `py -m pip install pandas matplotlib scikit-learn`
2. Download the dataset and put `data.csv` and `labels.csv` in the project folder.
3. Run `py cancer_analysis.py`. Close the first chart window to continue.

## Acknowledgments

Dataset: Fiorini, S. (2016). *gene expression cancer RNA-Seq*. UCI Machine Learning Repository. https://doi.org/10.24432/C5R88H

I used an AI assistant for guidance on the code and this README.
