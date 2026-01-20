# Statistical Analysis of Salary Distributions: Software Engineers vs. Data Scientists
**Author:** Samir Student
**Date:** December 17, 2025

## 1. Introduction & Research Question
The technology sector is known for high compensation, but does the specific role significantly impact starting salary? This report investigates the salary distributions of two prominent roles: **Software Engineers** and **Data Scientists**.

**Research Question:** Is there a statistically significant difference in the mean minimum starting salary between Software Engineers and Data Scientists?

**Hypotheses:**
- **Null Hypothesis ($H_0$):** $\mu_{SE} = \mu_{DS}$ (The mean minimum salaries are equal).
- **Alternative Hypothesis ($H_1$):** $\mu_{SE} \neq \mu_{DS}$ (The mean minimum salaries are not equal).

## 2. Methods
### Data Source
The analysis uses the "Job Market Insight" dataset from Kaggle.
- **Dataset Location:** `/home/samir/Downloads/job-market-insight/job_market.csv`

### Data Cleaning & Processing
1.  **Filtering:** The dataset was filtered to include job titles containing "Software Engineer" and "Data Scientist" (case-insensitive).
    *   *Note:* The original proposal intended to compare "Data Engineers", but due to insufficient data for that specific title (0 records found), the analysis pivoted to "Data Scientists" (13 records found) as the most comparable data-focused engineering role.
2.  **Salary Parsing:** The `salary_min` and `salary_max` columns were used directly. Rows with missing salary data were excluded.
3.  **Sample Size:**
    - Software Engineers: $n_1 = 25$
    - Data Scientists: $n_2 = 13$

### Statistical Test
A **Two-Sample t-test** (Welch’s t-test) was performed to compare the means of the two independent groups, assuming unequal variances. The significance level ($\alpha$) was set at 0.05.

## 3. Results

### Descriptive Statistics
| Role | Sample Size ($n$) | Mean Salary ($\bar{x}$) | Standard Deviation ($s$) |
| :--- | :---: | :---: | :---: |
| **Software Engineer** | 25 | \$101,200.88 | \$20,593.41 |
| **Data Scientist** | 13 | \$105,362.15 | \$20,541.16 |

### Hypothesis Testing
- **T-statistic:** -0.5919
- **P-value:** 0.5593

## 4. Visualization

### Salary Distribution (Histogram & Gaussian Fit)
The histogram below shows the frequency distribution of minimum salaries for both roles. A Gaussian (Normal) curve is overlaid for the Software Engineer group to assess normality.

![Salary Distribution](salary_distribution.png)

### Salary Comparison (Boxplot)
The boxplot provides a visual summary of the central tendency and dispersion of the data.

![Salary Boxplot](salary_boxplot.png)

## 5. Interpretation & Conclusion
The Two-Sample t-test yielded a **p-value of 0.5593**, which is greater than the significance level of 0.05.

**Conclusion:** We **fail to reject the null hypothesis**. There is not enough statistical evidence to conclude that there is a significant difference in the mean starting salaries between Software Engineers and Data Scientists in this dataset. The observed difference in means (approx. \$4,000) is likely due to random sampling variation.

## 6. Connection to Math 32 Concepts
This analysis directly applies several core concepts from Math 32:
- **Random Variables & PDFs:** We modeled salary as a continuous random variable. The histograms allow us to visualize the **Probability Density Function (PDF)** of the underlying population. The overlay of the Gaussian curve tests the assumption that salary data follows a **Normal Distribution** ($X \sim N(\mu, \sigma^2)$).
- **Parameter Estimation:** We calculated **sample means** ($\bar{x}$) and **sample variances** ($s^2$) as unbiased estimators for the true population parameters ($\mu$ and $\sigma^2$).
- **Hypothesis Testing:** The core of the analysis relied on **statistical inference** using the t-test. We formulated null and alternative hypotheses and used the **p-value** to make a decision based on the probability of observing such extreme results under the null hypothesis.
