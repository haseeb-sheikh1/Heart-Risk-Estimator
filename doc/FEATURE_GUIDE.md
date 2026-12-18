# Heart Risk Estimator — Understanding the inputs

This guide explains the form in everyday language. The model learns patterns from past records. Its percentage is an estimate of the dataset label and cannot diagnose heart disease. Educational project, not medical advice.

## Patient details

**Age** is age in years. Heart disease patterns can vary with age. In this fitted model, age has a small positive association with the score when other inputs stay fixed.

**Sex** is recorded as M or F in this dataset. The model has learned a higher score for M relative to F when other inputs are held fixed. These two categories are the limits of the dataset's encoding.

## Symptoms and measurements

**Chest pain type** describes the recorded kind of chest discomfort.

- TA means typical angina, a pattern of discomfort associated with reduced blood flow to the heart.
- ATA means atypical angina, symptoms that do not fit the full typical pattern.
- NAP means non-anginal pain, chest pain classified as unlikely to be angina.
- ASY means asymptomatic, with no reported chest pain in this category.

In this model, TA, ATA and NAP each have lower scores relative to ASY with other fields fixed. This reflects the records and their labels and does not mean that chest pain protects someone.

**Resting blood pressure (RestingBP)** is the pressure of blood against artery walls while resting. This dataset records a single number in mmHg. It generally represents systolic pressure, the pressure when the heart contracts. A reading such as 130 refers to that upper number. The model gives this field a small positive contribution as it increases.

**Cholesterol** is a blood measurement of total cholesterol, in mg/dL. Cholesterol is a waxy substance needed by the body. Its relationship to heart health depends on more than this single number. The model gives the measured value a small positive association. Unknown values are filled with the training median and marked with a separate flag. In this dataset the missing flag raises the score, which may reflect how records were collected.

**Fasting blood sugar (FastingBS)** describes glucose in blood after fasting. The form uses the dataset's code of 1 when the value exceeds 120 mg/dL and 0 otherwise. It is a yes/no indicator, not the glucose measurement itself. The model assigns a higher score to 1 with other inputs fixed.

**Resting ECG (RestingECG)** is an electrical recording of the heart at rest. Normal means the recording was classified as normal. ST means an ST-T wave abnormality was recorded. LVH indicates ECG evidence of thickening of the heart's left pumping chamber. In the fitted model, Normal and ST have slightly lower scores relative to LVH.

**Maximum heart rate (MaxHR)** is the highest heart rate reached during the exercise test, in beats per minute. It is a measured exercise result. This model associates higher values with a lower score when other inputs stay fixed.

**Exercise angina (ExerciseAngina)** records whether chest discomfort classified as angina occurred during exercise. Y means yes and N means no. The model assigns Y a higher score than N with other inputs fixed.

**Oldpeak** measures the change in the ECG ST segment during exercise relative to rest, commonly described as ST depression. It is entered as a number in the dataset's ST measurement units. Higher values increase the model score with other inputs fixed.

**ST slope (ST_Slope)** describes the direction of the ST segment at peak exercise. Up slopes upward, Flat is approximately level and Down slopes downward. The fitted model gives Up a lower score and Flat a higher score relative to Down.

## How the result is formed

The model combines all inputs into one score and converts it to a probability. Each field can change the score while the others stay fixed. The effect on the displayed percentage depends on the other inputs too. A probability at or above 45% receives the High risk label in the included model. Below 45% receives Lower risk.

The label describes this model's classification of the dataset outcome. It does not establish whether a person has disease, and the associations do not prove that a feature causes disease. Do not use this form for medical decisions.

## References

- [Dataset description on Kaggle](https://www.kaggle.com/datasets/fedesoriano/heart-failure-prediction)
- [UCI Heart Disease dataset and variable descriptions](https://archive.ics.uci.edu/dataset/45/heart+disease)

Model contribution descriptions refer to the included fitted logistic regression model and can change after retraining.
