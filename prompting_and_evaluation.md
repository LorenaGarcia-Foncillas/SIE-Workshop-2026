# Prompting Techniques and Evaluation Metrics

This document introduces the prompting strategies and evaluation metrics we will use during the workshop to extract structured data from radiology reports.

---

## Prompting Techniques

When using a large language model for information extraction, the **prompt** is the instruction we give to the model. How we write the prompt has a significant impact on the quality of the output. Below are two common approaches.

### Zero-Shot Prompting

In zero-shot prompting, we ask the model to perform a task **without providing any examples**. The model relies entirely on its pre-trained knowledge to understand what is being asked.

**Example:**

```
Extract the tumour location from the following radiology report.

Report: There is a 12 mm right frontal extra axial enhancing lesion,
most likely to represent an incidental meningioma.

Tumour location:
```

**When to use:** As a starting point to assess baseline model performance before investing time in crafting examples.

**Limitations:** The model may interpret the task differently than intended, produce inconsistent output formats, or miss relevant details.

### Few-Shot Prompting

In few-shot prompting, we include **one or more worked examples** in the prompt to show the model exactly what we expect. This helps guide the output format, level of detail, and how to handle edge cases.

**Example:**

```
Extract the tumour location from the following radiology report.

Example 1:
Report: MRI demonstrates a left sphenoid wing meningioma with
mild surrounding oedema.
Tumour location: left sphenoid wing

Example 2:
Report: There is a large enhancing extra-axial mass arising from the
right tentorium, consistent with a meningioma.
Tumour location: right tentorium

Now extract from this report:
Report: There is a 12 mm right frontal extra axial enhancing lesion,
most likely to represent an incidental meningioma.
Tumour location:
```

**When to use:** When zero-shot results are inconsistent or when the task requires a specific output format.

**Tips for selecting examples:**
- Choose examples that are representative of the variety in your dataset
- Include at least one straightforward case and one more complex case
- Keep the format consistent across all examples

---

## Evaluation Metrics

After extracting structured data from the reports, we need to measure how well the model performed. We do this by comparing the model's output against a **ground truth** — the annotations we created in Label Studio.

Evaluation can be done at two levels:

- **Entity-level:** Evaluate each extracted field (e.g., tumour location, tumour size) individually across all reports. This tells you which types of information the model handles well and where it struggles.
- **Report-level:** Evaluate whether all fields in a given report were extracted correctly. This gives an overall picture of how reliable the pipeline is on a per-report basis.

The metrics below can be applied at either level.

### Precision

Of everything the model extracted, how much was correct?

```
Precision = True Positives / (True Positives + False Positives)
```

- **True Positive (TP):** The model extracted a value and it matches the ground truth
- **False Positive (FP):** The model extracted a value but it is wrong or does not exist in the ground truth

**High precision** means the model rarely produces incorrect extractions. It may still miss some entities, but what it does extract is reliable.

### Recall

Of everything in the ground truth, how much did the model find?

```
Recall = True Positives / (True Positives + False Negatives)
```

- **False Negative (FN):** The ground truth contains a value but the model failed to extract it

**High recall** means the model rarely misses information. It may include some incorrect extractions, but it captures most of what is there.

### F1-Score

The F1-score is the harmonic mean of precision and recall. It provides a single number that balances both.

```
F1 = 2 × (Precision × Recall) / (Precision + Recall)
```

An F1-score of 1.0 means perfect precision and recall. A low F1-score indicates that either precision or recall (or both) are poor.

### Worked Example

Suppose we have 5 reports and we are extracting **tumour location**:

| Report | Ground Truth | Model Output | Result |
|--------|-------------|-------------|--------|
| 1 | left frontal | left frontal | TP |
| 2 | right CPA | right cerebellopontine angle | Partial match |
| 3 | olfactory groove | olfactory groove | TP |
| 4 | left sphenoid wing | — (not extracted) | FN |
| 5 | — (not present) | right parietal | FP |

Using **strict matching** (exact string match):
- TP = 2, FP = 2 (report 2 partial + report 5), FN = 1
- Precision = 2 / (2 + 2) = 0.50
- Recall = 2 / (2 + 1) = 0.67
- F1 = 2 × (0.50 × 0.67) / (0.50 + 0.67) = 0.57

### Strict vs Lenient Matching

When comparing extracted text to the ground truth, you need to decide how strict the comparison should be:

- **Strict (exact match):** The extracted text must match the ground truth exactly. Simple but can penalise correct extractions that differ in phrasing (e.g., "right CPA" vs "right cerebellopontine angle").
- **Lenient (partial match):** Allows for acceptable variations in wording, abbreviations, or level of detail. More realistic for clinical text, but requires defining what counts as a match.

For the workshop, we recommend starting with strict matching for simplicity, then discussing cases where lenient matching might be more appropriate.
