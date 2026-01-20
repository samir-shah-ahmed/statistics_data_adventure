import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# File path
DATA_PATH = '/stats/job_market.csv'

def categorize_title(title):
    title_lower = str(title).lower()
    if 'software engineer' in title_lower:
        return 'Software Engineer'
    elif 'data scientist' in title_lower:
        return 'Data Scientist'
    else:
        return None

def main():
    print("Loading dataset...")
    df = pd.read_csv(DATA_PATH)
    print(f"Initial rows: {len(df)}")
    
    # Standardize Job Titles
    print("Categorizing job titles...")
    df['Standardized_Title'] = df['job_title'].apply(categorize_title)
    
    # Filter for relevant titles
    df_filtered = df.dropna(subset=['Standardized_Title'])
    print(f"Rows after title filtering: {len(df_filtered)}")
    print(df_filtered['Standardized_Title'].value_counts())
    
    # Ensure salary columns are numeric
    df_filtered['salary_min'] = pd.to_numeric(df_filtered['salary_min'], errors='coerce')
    df_filtered['salary_max'] = pd.to_numeric(df_filtered['salary_max'], errors='coerce')
    
    # Drop rows with missing salary
    df_filtered = df_filtered.dropna(subset=['salary_min', 'salary_max'])
    print(f"Rows after salary cleaning: {len(df_filtered)}")

    # --- Statistical Analysis ---
    se_salaries = df_filtered[df_filtered['Standardized_Title'] == 'Software Engineer']['salary_min']
    ds_salaries = df_filtered[df_filtered['Standardized_Title'] == 'Data Scientist']['salary_min']

    print("\n--- Descriptive Statistics (Minimum Salary) ---")
    print(f"Software Engineer: Mean=${se_salaries.mean():.2f}, Std=${se_salaries.std():.2f}, N={len(se_salaries)}")
    print(f"Data Scientist:    Mean=${ds_salaries.mean():.2f}, Std=${ds_salaries.std():.2f}, N={len(ds_salaries)}")

    # T-Test
    print("\n--- Hypothesis Testing (Two-Sample t-test) ---")
    t_stat, p_val = stats.ttest_ind(se_salaries, ds_salaries, equal_var=False) # Welch's t-test
    print(f"T-statistic: {t_stat:.4f}")
    print(f"P-value: {p_val:.4e}")
    
    if p_val < 0.05:
        print("Result: Reject Null Hypothesis (Significant difference found)")
    else:
        print("Result: Fail to Reject Null Hypothesis (No significant difference)")

    # --- Visualization ---
    print("\nGenerating plots...")
    plt.figure(figsize=(10, 6))
    
    # Histograms
    plt.hist(se_salaries, bins=10, density=True, alpha=0.5, color='blue', label='Software Engineer')
    plt.hist(ds_salaries, bins=10, density=True, alpha=0.5, color='green', label='Data Scientist')
    
    # Overlay Gaussian for SE
    if len(se_salaries) > 1:
        mu_se, std_se = se_salaries.mean(), se_salaries.std()
        x = np.linspace(se_salaries.min(), se_salaries.max(), 100)
        p = stats.norm.pdf(x, mu_se, std_se)
        plt.plot(x, p, 'b--', linewidth=2, label='SE Normal Fit')

    plt.title('Distribution of Minimum Salaries: Software Engineer vs Data Scientist')
    plt.xlabel('Minimum Salary ($)')
    plt.ylabel('Density')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('salary_distribution.png')
    print("Saved salary_distribution.png")

    # Boxplot
    plt.figure(figsize=(8, 6))
    data_to_plot = [se_salaries, ds_salaries]
    plt.boxplot(data_to_plot, labels=['Software Engineer', 'Data Scientist'])
    plt.title('Salary Comparison by Role')
    plt.ylabel('Minimum Salary ($)')
    plt.grid(True, alpha=0.3)
    plt.savefig('salary_boxplot.png')
    print("Saved salary_boxplot.png")

if __name__ == "__main__":
    main()