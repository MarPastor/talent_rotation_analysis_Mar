# %%
# Import libraries
# -----------------------------------------------------------------------
# pip install -r requirements.txt

# Data handling
# -----------------------------------------------------------------------
import pandas as pd
import numpy as np
from pandas.api.types import is_numeric_dtype

# Visualization tools
# -----------------------------------------------------------------------
import matplotlib 
import matplotlib.pyplot as plt
import seaborn as sns
import squarify
import plotly.express as px
import plotly.subplots as sp
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from matplotlib.patches import Patch

# Data preprocessing and modeling
# -----------------------------------------------------------------------
from word2number import w2n
from scipy.stats import chi2_contingency, fisher_exact
import math
from scipy import stats
from statsmodels.graphics.mosaicplot import mosaic
import statsmodels.api as sm

# Configurations
# -----------------------------------------------------------------------
pd.set_option('display.max_columns', None) 
pd.set_option('display.float_format', '{:.2f}'.format)

import warnings
matplotlib.rcParams.update({'figure.max_open_warning': 0})
warnings.simplefilter(action='ignore', category=FutureWarning)
warnings.filterwarnings('ignore')
warnings.filterwarnings('ignore', category=UserWarning)

# %%
# Functions
# -----------------------------------------------------------------------

def gen_categorical_numerical_col_lists(df):
    """
    Generate lists of categorical and numerical columns in the DataFrame.

    Args:
    - df (DataFrame): The DataFrame to analyze.

    Returns:
    - categorical_cols (list): List of categorical column names.
    - numerical_cols (list): List of numerical column names.
    """
    
    # numerical order
    numerical_order = [
        'age', 'salary', 'joblevel', 'distancefromhome',
        'percentsalaryhike', 'yearssincelastpromotion','yearsatcompany','yearsincurrentrole',
        'yearswithcurrmanager', 'totalworkingyears', 'numcompaniesworked', 'trainingtimeslastyear',
        'environmentsatisfaction', 'jobinvolvement', 'jobsatisfaction', 'stockoptionlevel', 
        'relationshipsatisfaction', 'worklifebalance', 'performancerating'
    ]

    # Generate lists of categorical and numerical columns
    categorical_cols = [col for col in df.columns if df[col].dtype == 'object']
    numerical_cols = [col for col in df.columns if is_numeric_dtype(df[col])]

    # Eliminate employeenumber from numerical_cols if it exists
    if 'employeenumber' in numerical_cols:
        numerical_cols.remove('employeenumber')

    # Reorder numerical columns based on the predefined order
    numerical_cols = [col for col in numerical_order if col in numerical_cols]

    
    return categorical_cols, numerical_cols

def lineplot(df, numerical_cols):
    """
    Create line plots for each numerical column in the DataFrame.
    Numerical columns will be shown on the X-axis.

    Args:
    - df (DataFrame): The DataFrame containing the data.
    - numerical_cols (list): List of numerical column names to plot.
    """
    num_plots = len(numerical_cols)
    num_cols = 3  # Number of columns in the subplot grid
    num_rows = math.ceil(num_plots / num_cols)  # Calculate number of rows needed

    fig, axes = plt.subplots(num_rows, num_cols, figsize=(15, 5 * num_rows))
    axes = axes.flatten()  # Flatten the 2D array of axes for easy iteration

    for i, col in enumerate(numerical_cols):
        # swap the axes: the numerical column on the X-axis and the index on the Y-axis
        sns.lineplot(data=df, x=col, y=df.index, ax=axes[i])
        axes[i].set_title(f'Line Plot of {col}')
        axes[i].set_xlabel(col)
        axes[i].set_ylabel('n')

    # Remove any unused subplots
    for j in range(i + 1, len(axes)):
        fig.delaxes(axes[j])

    plt.tight_layout()
    plt.show()

def plot_histogram(df, numerical_cols):
    """
    Plot histograms for all numerical columns in the DataFrame.

    Args:
    - df (DataFrame): The DataFrame containing the data.
    - numerical_cols (list): List of numerical column names to plot.
    """
    axes = df[numerical_cols].hist(bins=25, figsize=(20, 10), color='skyblue')
    
    # If more than one axis, flatten the array for easy iteration
    axes = axes.flatten() if hasattr(axes, "flatten") else [axes]
    
    for ax, col in zip(axes, numerical_cols):
        mean_val = df[col].mean()
        ax.axvline(mean_val, color='blue', linestyle='dashed', linewidth=1)
        ax.set_title(f"Histogram of {col}. Mean = {mean_val:.2f}")

    for ax, col in zip(axes, numerical_cols):
        median_val = df[col].median()
        ax.axvline(median_val, color='black', linestyle='solid', linewidth=1)
    
    plt.tight_layout()
    plt.show()

def plot_boxplots(
    df,
    numerical_cols,
    category_col=None,
    n_cols=4,
    palette=None,
    mean_palette=None,
    orientation="vertical"
):
    """
    Plot boxplots for numerical columns, optionally grouped by a categorical column,
    with lines indicating the mean.

    Args:
    - df: DataFrame
    - numerical_cols: list of numerical columns
    - category_col: optional categorical column to group by (default None)
    - n_cols: number of plots per row
    - palette: dict of colors for categories (optional)
    - mean_palette: dict of colors for mean lines (optional)
    - orientation: "vertical" or "horizontal"
    """

    if category_col is not None:
        cats = df[category_col].unique()
        # If there are exactly 2 categories and no color palette is provided, use default colors.
        if len(cats) == 2:
            default_palette = {'No': "#dfba90", 'Yes': "#d3acee"}
            default_mean_palette = {'No': "#915B0C", 'Yes': "#5C1588"}
            palette = palette or default_palette
            mean_palette = mean_palette or default_mean_palette
        else:
            # For more than 2 categories, use dynamic color palettes from Seaborn
            if palette is None:
                palette_colors = sns.color_palette("tab20", n_colors=len(cats))
                palette = dict(zip(cats, palette_colors))
            if mean_palette is None:
                mean_colors = sns.color_palette("tab20b", n_colors=len(cats))
                mean_palette = dict(zip(cats, mean_colors))

    n_rows = int(np.ceil(len(numerical_cols) / n_cols))
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(6 * n_cols, 5 * n_rows))
    axes = axes.flatten()

    for i, col in enumerate(numerical_cols):
        ax = axes[i]

        if category_col is None:
            # Boxplot simple
            if orientation == "vertical":
                sns.boxplot(y=df[col], ax=ax, color="#8AB4F1", medianprops=dict(color="black", linewidth=2))
                mean_val = df[col].mean()
                ax.axhline(mean_val, color="#2B3EE9", linestyle=":", linewidth=2, label=f"Mean: {mean_val:.2f}")
            elif orientation == "horizontal":
                sns.boxplot(x=df[col], ax=ax, color="#8AB4F1", medianprops=dict(color="black", linewidth=2))
                mean_val = df[col].mean()
                ax.axvline(mean_val, color="#2B3EE9", linestyle=":", linewidth=2, label=f"Mean: {mean_val:.2f}")
            else:
                raise ValueError("orientation debe ser 'vertical' o 'horizontal'.")
            ax.set_title(f"Boxplot of {col}")
            ax.legend()

        else:
            # Boxplot for category
            if orientation == "vertical":
                sns.boxplot(data=df, x=category_col, y=col, ax=ax, palette=palette)
                for cat in cats:
                    mean_val = df[df[category_col] == cat][col].mean()
                    ax.axhline(mean_val, linestyle="--", linewidth=2, color=mean_palette.get(cat, "black"),
                               label=f"Mean {cat}: {mean_val:.2f}")
            elif orientation == "horizontal":
                sns.boxplot(data=df, y=category_col, x=col, ax=ax, palette=palette)
                for cat in cats:
                    mean_val = df[df[category_col] == cat][col].mean()
                    ax.axvline(mean_val, linestyle="--", linewidth=2, color=mean_palette.get(cat, "black"),
                               label=f"Mean {cat}: {mean_val:.2f}")
            else:
                raise ValueError("orientation debe ser 'vertical' o 'horizontal'.")
            ax.set_title(f"{col} vs {category_col}")
            ax.legend(loc="upper right")

    # Remove empty subplots
    for j in range(len(numerical_cols), len(axes)):
        fig.delaxes(axes[j])

    plt.tight_layout()
    plt.show()

def plot_pie_chart(df, col, by=None, title=None, palette=None, figsize=(6,6), drop_unknown=True):
    """
    Plot a pie chart for a categorical variable with optional sub-pies by another category.

    Args:
    - df (DataFrame): DataFrame.
    - col (str): Main categorical column.
    - by (str or None): Categorical column for subplots (facets), optional.
    - title (str or None): Title of the main plot.
    - palette (list of colors or None): Colors for the categories.
    - figsize (tuple): Size of the figure.
    - drop_unknown (bool): If True, remove rows where col or by == 'unknown'.
    """

    df_plot = df.copy()
    
    if drop_unknown:
        # Remove rows with 'unknown' in the column
        df_plot = df_plot[df_plot[col].str.lower() != 'unknown']
        # If 'by' is defined, remove 'unknown' from there as well
        if by is not None:
            df_plot = df_plot[df_plot[by].str.lower() != 'unknown']
    
    if by is None:
        # Pie chart for single variable without facets
        counts = df_plot[col].value_counts()
        labels = counts.index
        sizes = counts.values
        if palette is None:
            palette = sns.color_palette('Set2', len(sizes))
        explode = [0.1 if i == sizes.argmax() else 0.05 for i in range(len(sizes))]
        
        fig, ax = plt.subplots(figsize=figsize)
        ax.pie(
            sizes,
            labels=labels,
            autopct='%1.1f%%',
            startangle=140,
            colors=palette,
            explode=explode,
            textprops={'fontsize': 12, 'weight':'bold', 'color':'#333333'},
            pctdistance=0.75,
            labeldistance=1.05,
            wedgeprops={'edgecolor':'white', 'linewidth':1.5}
        )
        ax.set_title(title or f'Distribution of {col}', fontsize=16, weight='bold', color='#333333', horizontalalignment='center')
        ax.axis('equal')
        plt.show()
    
    else:
        # Subplots for subcategories
        subcategories = df_plot[by].dropna().unique()
        n_cols = 3
        n_rows = int(np.ceil(len(subcategories)/n_cols))
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(6*n_cols,6*n_rows))
        axes = np.array(axes).flatten()
        
        for i, sub in enumerate(subcategories):
            subset = df_plot[df_plot[by]==sub]
            counts = subset[col].value_counts()
            labels = counts.index
            sizes = counts.values
            if palette is None:
                palette = sns.color_palette('Set2', len(sizes))
            explode = [0.1 if j==sizes.argmax() else 0.05 for j in range(len(sizes))]
            
            axes[i].pie(
                sizes,
                labels=labels,
                autopct='%1.1f%%',
                startangle=140,
                colors=palette,
                explode=explode,
                textprops={'fontsize': 10, 'weight':'bold', 'color':'#333333'},
                pctdistance=0.75,
                labeldistance=1.05,
                wedgeprops={'edgecolor':'white', 'linewidth':1.2}
            )
            axes[i].set_title(f'{by}: {sub}', fontsize=14, weight='bold', color='#333333')
            axes[i].axis('equal')
        
        # Remove empty axes
        for j in range(len(subcategories), len(axes)):
            fig.delaxes(axes[j])

        # Suptitle centrado
        fig.suptitle(title or f'{col} by {by}', fontsize=18, weight='bold', color='#333333', y=0.98)
        plt.tight_layout(rect=[0,0,1,0.95])
        plt.show()

def interactive_pie_chart(df, col, by=None, title=None, palette='Set2', hole=0.3):
    """
    Create an interactive pie chart with optional subplots by another categorical variable.
    Palette can be a Plotly string or a dictionary {category: color}.
    """
    if by is None:
        counts = df[col].value_counts().reset_index()
        counts.columns = [col, 'count']

        if isinstance(palette, dict):
            fig = px.pie(
                counts,
                names=col,
                values='count',
                title=title or f'{col} distribution',
                hole=hole,
                color=col,
                color_discrete_map=palette
            )
        else:
            fig = px.pie(
                counts,
                names=col,
                values='count',
                title=title or f'{col} distribution',
                hole=hole,
                color=col,
                color_discrete_sequence=getattr(px.colors.qualitative, palette)
            )

        fig.update_traces(
            hovertemplate="<b>%{label}</b><br>Total: %{value}<br>Percentage: %{percent}"
        )
        fig.show()
        
    else:
        categories = df[by].dropna().unique()
        n_cols = 3
        n_rows = int(np.ceil(len(categories) / n_cols))

        specs = [[{'type':'domain'}]*n_cols for _ in range(n_rows)]
        fig = make_subplots(
            rows=n_rows, cols=n_cols, specs=specs,
            subplot_titles=[f"{by}: {c}" for c in categories]
        )

        for i, cat in enumerate(categories):
            subset = df[df[by]==cat]
            counts = subset[col].value_counts().reset_index()
            counts.columns = [col, 'count']
            row = i // n_cols + 1
            colpos = i % n_cols + 1

            if isinstance(palette, dict):
                colors = [palette.get(label, '#000000') for label in counts[col]]  # fallback negro
            else:
                colors = getattr(px.colors.qualitative, palette)

            fig.add_trace(
                go.Pie(
                    labels=counts[col],
                    values=counts['count'],
                    hole=hole,
                    marker_colors=colors,
                    hovertemplate="<b>%{label}</b><br>Total: %{value}<br>Percentage: %{percent}"
                ),
                row=row,
                col=colpos
            )

        fig.update_layout(
            title_text=title or f"{col} by {by}",
            height=300 * n_rows,
            width=350 * n_cols,
            showlegend=True
        )
        fig.show()

def plot_correlation_matrix(df, cols):
    """
    Plot a correlation matrix heatmap for the specified numerical columns in the DataFrame.

    Args:
    - df: DataFrame
    - cols: list of str, numerical columns to include in the correlation matrix
    """
    corr = df[cols].corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))

    plt.figure(figsize=(16, 12))
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='coolwarm', annot_kws={'size': 12})
    plt.title('Correlation Matrix (Lower Triangle)', fontsize=16)
    plt.tight_layout()
    plt.show()

def scatter_plot(df, x_cols, y_col='salary', category_col=None, facet_col=None,
                 n_cols=2, figsize_per_plot=(6,5), palette=None, regression=True):
    """
    Flexible scatter plots for numeric columns vs a target numeric column.
    Can color by a categorical variable and facet by a second categorical variable.
    Optionally includes regression lines.

    Args:
    - df: pandas DataFrame
    - x_cols: str or list of numeric columns to plot vs y_col
    - y_col: numeric column for y-axis
    - category_col: primary categorical column to color points by (optional)
    - facet_col: secondary categorical column to facet by (optional)
    - n_cols: number of subplots per row when facet_col is None
    - figsize_per_plot: size of each subplot (width, height)
    - palette: dict mapping category_col values to colors (optional)
    - regression: bool, if True includes regression line, else scatter only
    """

    if isinstance(x_cols, str):
        x_cols = [x_cols]

    x_cols_to_plot = [col for col in x_cols if col != y_col]
    if not x_cols_to_plot:
        print(f"No columns to plot against {y_col}.")
        return

    # Create palette if category_col is not None and not passed
    if category_col is not None and palette is None:
        unique_cats = df[category_col].dropna().unique()
        default_colors = sns.color_palette(n_colors=len(unique_cats))
        palette = {cat: color for cat, color in zip(unique_cats, default_colors)}

    # Function to plot each subplot
    def plot_subplot(subset_df, ax, x_col):
        if category_col is None:
            sns.scatterplot(data=subset_df, x=x_col, y=y_col, alpha=0.7, ax=ax)
            if regression:
                sns.regplot(data=subset_df, x=x_col, y=y_col, scatter=False, color='red', ax=ax)
        else:
            for cat in subset_df[category_col].dropna().unique():
                cat_subset = subset_df[subset_df[category_col] == cat]
                # Always points with scatterplot for the legend
                sns.scatterplot(data=cat_subset, x=x_col, y=y_col,
                                color=palette[cat], alpha=0.7, label=cat, ax=ax)
                if regression:
                    sns.regplot(data=cat_subset, x=x_col, y=y_col, scatter=False,
                                line_kws={'color': palette[cat]}, ax=ax)
        ax.set_title(f'{x_col.capitalize()} vs {y_col.capitalize()}' +
                     (f' by {category_col.capitalize()}' if category_col else ''))
        ax.set_xlabel(x_col.capitalize())
        ax.set_ylabel(y_col.capitalize())
        if category_col:
            ax.legend(title=category_col.capitalize())

    # If no facet_col, use subplots
    if facet_col is None:
        n_rows = math.ceil(len(x_cols_to_plot) / n_cols)
        fig, axes = plt.subplots(n_rows, n_cols,
                                 figsize=(figsize_per_plot[0]*n_cols, figsize_per_plot[1]*n_rows))
        axes = axes.flatten()
        for i, x_col in enumerate(x_cols_to_plot):
            plot_subplot(df, axes[i], x_col)
        # Remove empty axes
        for j in range(len(x_cols_to_plot), len(axes)):
            fig.delaxes(axes[j])
        plt.tight_layout()
        plt.show()

    else:
        # Create a plot for each facet_col value
        facet_values = df[facet_col].dropna().unique()
        for facet_val in facet_values:
            subset_facet = df[df[facet_col] == facet_val]
            plt.figure(figsize=(figsize_per_plot[0]*len(x_cols_to_plot), figsize_per_plot[1]))
            for x_col in x_cols_to_plot:
                plot_subplot(subset_facet, plt.gca(), x_col)
            title = f'{y_col.capitalize()} vs X columns'
            if category_col:
                title += f' by {category_col.capitalize()}'
            title += f'\n{facet_col.capitalize()}: {facet_val}'
            plt.title(title)
            plt.xlabel('X columns')
            plt.ylabel(y_col.capitalize())
            plt.tight_layout()
            plt.show()

def violinplot_with_pvalue(df, numerical_cols, category_col='attrition', alpha=0.05, figsize=(7,5), palette=None):
    """
    Generates violin plots for numerical variables by category and prints p-values of hypothesis tests,
    including group means. Supports parametric and non-parametric tests depending on normality and variance.

    Args:
    - df: pandas DataFrame
    - numerical_cols: list of numeric columns to plot
    - category_col: categorical column to group by
    - alpha: significance level
    - figsize: figure size for each plot
    - palette: dictionary or list of colors for categories
    """

    if isinstance(numerical_cols, str):
        numerical_cols = [numerical_cols]

    categories = df[category_col].dropna().unique()
    if palette is None:
        colors = sns.color_palette("Set2", n_colors=len(categories))
        palette = dict(zip(categories, colors))

    for col in numerical_cols:
        plt.figure(figsize=figsize)

        # Prepare data for each group
        group_data = [df[df[category_col] == cat][col].dropna() for cat in categories]

        # Hypothesis test function
        def hypothesis_test(alpha, *args):
            if len(args) < 2:
                raise ValueError("At least two groups are required for hypothesis testing.")

            # Check normality
            normality = []
            for group in args:
                if len(group) > 50:
                    p_norm = stats.kstest(group, 'norm').pvalue
                else:
                    p_norm = stats.shapiro(group).pvalue
                normality.append(p_norm > 0.05)
            data_normal = all(normality)

            # Check variance equality
            if data_normal:
                p_var = stats.bartlett(*args).pvalue
            else:
                p_var = stats.levene(*args, center="median").pvalue
            equal_var = p_var > 0.05

            # Apply appropriate test
            if data_normal:
                if equal_var:
                    p_val = stats.ttest_ind(*args, equal_var=True).pvalue
                    test_used = "Student's t-test (equal variances)"
                else:
                    p_val = stats.ttest_ind(*args, equal_var=False).pvalue
                    test_used = "Welch's t-test (unequal variances)"
            else:
                try:
                    p_val = stats.mannwhitneyu(*args).pvalue
                    test_used = "Mann-Whitney U (non-parametric)"
                except:
                    p_val = stats.kruskal(*args).pvalue
                    test_used = "Kruskal-Wallis (non-parametric)"

            result = {
                "normality": normality,
                "data_normal": data_normal,
                "p_value_variance": p_var,
                "equal_var": equal_var,
                "test_used": test_used,
                "p_value": p_val,
                "conclusion": "Reject H0 (significant difference)" if p_val < alpha else "Fail to reject H0 (no significant difference)"
            }
            return result

        # Run hypothesis test
        result = hypothesis_test(alpha, *group_data)

        # Print results
        print(f"\n📊 Hypothesis Test for {col} vs {category_col} 📊")
        print(f"Data normality (per group): {result['normality']}")
        print(f"Data overall normal: {result['data_normal']}")
        print(f"Variance equality: {'Equal' if result['equal_var'] else 'Unequal'} (p = {result['p_value_variance']:.4f})")
        print(f"Test applied: {result['test_used']}")
        print(f"p-value: {result['p_value']:.4f}")

        # Print group means
        group_means = df.groupby(category_col)[col].mean()
        print("Group means:")
        for cat, mean_val in group_means.items():
            print(f"  {cat}: {mean_val:.2f}")

        print(f"Conclusion: {result['conclusion']}\n")

        # Plot violin
        sns.violinplot(x=category_col, y=col, data=df, palette=palette)
        plt.title(f'{col} by {category_col} (p={result["p_value"]:.4f}, {result["test_used"]})')
        plt.xlabel(category_col.capitalize())
        plt.ylabel(col.capitalize())
        plt.tight_layout()
        plt.show()

def plot_categorical_counts(df, cols, n_cols=3, show_percent=False):
    """
    Plot countplots for categorical columns in a DataFrame,
    with optional percentage labels.

    Args:
    - df: DataFrame
    - cols: str or list of str, categorical columns to plot
    - n_cols: int, number of subplots per row when plotting multiple columns
    - show_percent: bool, if True show percentages instead of absolute counts
    """
    
    # If only one column is provided as string, convert to list
    if isinstance(cols, str):
        cols = [cols]
    
    def add_labels(ax, col):
        total = len(df[col])
        for p in ax.patches:
            height = p.get_height()
            if show_percent:
                label = f'{100*height/total:.1f}%'
            else:
                label = f'{int(height)}'
            ax.annotate(label,
                        (p.get_x() + p.get_width()/2., height),
                        ha='center', va='bottom', fontsize=10)
    
    if len(cols) == 1:
        # Single plot
        plt.figure(figsize=(6,4))
        col = cols[0]
        ax = sns.countplot(data=df, x=col, order=df[col].value_counts().index)
        plt.title(f'{col.capitalize()}')
        plt.xticks(rotation=45, ha='right')
        add_labels(ax, col)
        plt.show()
    else:
        # Multiple columns -> subplots
        n_rows = int(np.ceil(len(cols) / n_cols))
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(6*n_cols, 4*n_rows))
        axes = axes.flatten()
        
        for i, col in enumerate(cols):
            ax = sns.countplot(data=df, x=col, order=df[col].value_counts().index, ax=axes[i], palette='pastel')
            axes[i].set_title(f'{col.capitalize()} distribution')
            axes[i].tick_params(axis='x', rotation=45)
            add_labels(ax, col)

        # Eliminate empty axes
        for j in range(len(cols), len(axes)):
            fig.delaxes(axes[j])
        
        plt.tight_layout()
        plt.show()

def plot_categorical(df, cols, group_by=None, palette=None, subplot=False):
    """
    Plot categorical columns as bar charts. Optionally group by another categorical variable.
    Performs statistical tests (Chi2 or Fisher) if group_by is provided.

    Args:
    - df: pandas DataFrame
    - cols: str or list of categorical columns to plot
    - group_by: optional categorical column to group bars by
    - palette: list of colors to use
    - subplot: bool, if True plots all columns in a single subplot grid
    """
    
    if isinstance(cols, str):
        cols = [cols]
    
    cols_to_plot = [c for c in cols if c != group_by]
    
    if subplot:
        n_cols = 3
        n_rows = int(np.ceil(len(cols_to_plot) / n_cols))
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(6*n_cols, 5*n_rows))
        axes = axes.flatten()
    else:
        axes = [None] * len(cols_to_plot)  # Placeholder for consistent iteration
    
    for i, col in enumerate(cols_to_plot):
        ax = axes[i] if subplot else None
        
        # Filter out possible "unknown" values
        df_filtered = df[df[col].str.lower() != 'unknown']
        if group_by is not None:
            df_filtered = df_filtered[df_filtered[group_by].notna()]
        
        if group_by is None:
            # Barchart simple
            counts = df_filtered[col].value_counts(normalize=True) * 100
            ax_plot = counts.plot(kind='bar', stacked=False, figsize=(7,4) if not subplot else None, color=palette, ax=ax)
            ax_plot.set_ylabel('Percentage (%)')
            ax_plot.set_title(f'{col}')
            for container in ax_plot.containers:
                ax_plot.bar_label(container, fmt='%.1f%%', label_type='edge')
            ax_plot.set_xticklabels(ax_plot.get_xticklabels(), rotation=45, ha='right')
        
        else:
            # Bar chart grouped by group_by
            contingency_abs = pd.crosstab(df_filtered[col], df_filtered[group_by])
            
            # Statistical test
            if contingency_abs.shape == (2, 2):
                _, p_chi, _, expected = chi2_contingency(contingency_abs)
                if (expected < 5).any():
                    _, p_val = fisher_exact(contingency_abs)
                    test_label = f"Fisher p-value: {p_val:.4f}"
                else:
                    test_label = f"Chi2 p-value: {p_chi:.4f}"
            else:
                _, p_chi, _, _ = chi2_contingency(contingency_abs)
                test_label = f"Chi2 p-value: {p_chi:.4f}"
            
            contingency_pct = pd.crosstab(df_filtered[col], df_filtered[group_by], normalize='columns') * 100
            ax_plot = contingency_pct.plot(kind='bar', stacked=False, figsize=(7,4) if not subplot else None,
                                          color=palette, ax=ax)
            ax_plot.set_ylabel('Percentage (%)')
            ax_plot.set_title(f'{col} vs {group_by}\n{test_label}')
            for container in ax_plot.containers:
                ax_plot.bar_label(container, fmt='%.1f%%', label_type='edge')
            ax_plot.set_xticklabels(ax_plot.get_xticklabels(), rotation=45, ha='right')
    
    # Remove empty axes if there are subplots
    if subplot:
        for j in range(len(cols_to_plot), len(axes)):
            fig.delaxes(axes[j])
        plt.tight_layout()
    
    if not subplot:
        plt.tight_layout()
        plt.show()
    else:
        plt.show()

def plot_mosaic(df, cols, drop_unknown=True, colors=None, title=None, figsize=(12,8), show_full_labels=False, add_legend=True):
    """
    Plot a mosaic plot for multiple categorical variables.

    Args:
    - df: DataFrame
    - cols: list of str, categorical columns to plot
    - drop_unknown: bool, if True removes rows with 'unknown' in any of the cols
    - colors: dict or function, mapping category keys to colors (default: Yes/No example)
    - title: str, title of the plot
    - figsize: tuple, figure size
    - show_full_labels: bool, if True shows all variable names + values as labels
    - add_legend: bool, if True adds legend with categories
    """
    df_plot = df.copy()
    
    if drop_unknown:
        for c in cols:
            df_plot = df_plot[df_plot[c].str.lower() != 'unknown']
        df_plot = df_plot.dropna(subset=cols)
    
    # Default color function: Attrition example
    if colors is None:
        colors = lambda key: {'color': '#d3acee' if 'Yes' in key else '#dfba90'}
    
    # Labelizer: full or last only
    if show_full_labels:
        def labelizer(key):
            return " | ".join([f"{col}: {val}" for col, val in zip(cols, key)])
    else:
        def labelizer(key):
            return key[-1]
    
    # Plot
    plt.figure(figsize=figsize)
    mosaic(df_plot, cols, properties=colors, gap=0.04, labelizer=labelizer)
    
    plt.title(title or f"Mosaic plot: {' vs '.join(cols)}", fontsize=16, weight='bold')
    
    # Optional legend
    if add_legend and isinstance(colors, dict):
        handles = [Patch(color=col, label=lab) for lab, col in colors.items()]
        plt.legend(handles=handles, title="Legend", bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.show()

def plot_treemap(
    df, col, by=None, title=None, palette=None, figsize=(8, 6), show_pct=True, drop_unknown=True, n_cols=3
):
    """
    Plot a treemap for a categorical variable with optional subplots by another categorical variable.

    Args:
    - df: pandas DataFrame
    - col: str, main categorical column
    - by: str or None, secondary categorical column to facet by
    - title: str or None, main title
    - palette: list of colors or seaborn palette name
    - figsize: tuple, size of each subplot
    - show_pct: bool, whether to show percentages in labels
    - drop_unknown: bool, whether to drop rows where col or by == 'unknown'
    - n_cols: int, max number of plots per row
    """

    df_plot = df.copy()

    # Filter "unknown"
    if drop_unknown:
        df_plot = df_plot[~df_plot[col].str.lower().eq("unknown")]
        if by is not None:
            df_plot = df_plot[~df_plot[by].str.lower().eq("unknown")]

    if by is None:
        # Case without facets
        counts = df_plot[col].value_counts()
        total = counts.sum()
        labels = [f"{k}\n{v/total:.1%}" if show_pct else f"{k}\n{v}" for k, v in counts.items()]
        colors = sns.color_palette(palette, len(counts)) if isinstance(palette, str) else (palette or sns.color_palette("Set3", len(counts)))

        plt.figure(figsize=figsize)
        squarify.plot(sizes=counts.values, label=labels, color=colors, alpha=0.8)
        plt.axis("off")
        plt.title(title or f"Treemap of {col}", fontsize=16, weight="bold", loc="center")
        plt.show()

    else:
        # Case with facets
        categories = df_plot[by].dropna().unique()
        n_cols = min(n_cols, len(categories))  # adjust n_cols if fewer categories
        n_rows = int(np.ceil(len(categories) / n_cols))

        fig, axes = plt.subplots(
            n_rows,
            n_cols,
            figsize=(figsize[0] * n_cols, figsize[1] * n_rows),
        )
        axes = np.array(axes).flatten()

        for i, cat in enumerate(categories):
            subset = df_plot[df_plot[by] == cat]
            counts = subset[col].value_counts()
            total = counts.sum()
            labels = [f"{k}\n{v/total:.1%}" if show_pct else f"{k}\n{v}" for k, v in counts.items()]
            colors = sns.color_palette(palette, len(counts)) if isinstance(palette, str) else (palette or sns.color_palette("Set3", len(counts)))

            squarify.plot(sizes=counts.values, label=labels, color=colors, alpha=0.8, ax=axes[i])
            axes[i].axis("off")
            axes[i].set_title(f"{by}: {cat}", fontsize=14, weight="bold")

        # Eliminate empty subplots
        for j in range(len(categories), len(axes)):
            fig.delaxes(axes[j])

        if title:
            fig.suptitle(title, fontsize=18, weight="bold", y=0.92)

        fig.tight_layout(rect=[0, 0, 1, 0.95])  # space for the title
        plt.show()

def logistic_regression_analysis(df, target_col, numerical_cols=[], categorical_cols=[]):
    """
    Logistic regression with numeric and categorical predictors.
    Returns Odds Ratios, 95% CI, and p-values.
    """

    import pandas as pd
    import numpy as np
    import statsmodels.api as sm

    # Ensure target is numeric (0/1)
    y = df[target_col].copy()
    if y.dtype == 'O' or not np.issubdtype(y.dtype, np.number):
        y = pd.factorize(y)[0]

    # Numeric columns
    X_numeric = df[numerical_cols].apply(pd.to_numeric, errors='coerce') if numerical_cols else pd.DataFrame()

    # Categorical columns to dummies
    X_categorical = pd.DataFrame()
    if categorical_cols:
        X_categorical = pd.get_dummies(df[categorical_cols], drop_first=True)
        X_categorical = X_categorical.apply(pd.to_numeric, errors='coerce')

    # Combine numeric + categorical
    X = pd.concat([X_numeric, X_categorical], axis=1)

    # Drop rows with NaN
    combined = pd.concat([X, pd.Series(y, name=target_col)], axis=1).dropna()
    X = combined.drop(columns=target_col).astype(float)
    y = combined[target_col].astype(float)

    # 🚨 New verification: if no predictors, we exit
    if X.shape[1] == 0:
        print(f"⚠️ Skipping regression: no valid predictors for {numerical_cols + categorical_cols}")
        return None

    # Add constant
    X = sm.add_constant(X)

    # Fit logistic regression
    model = sm.Logit(y, X).fit(disp=False)

    # Calculate Odds Ratios and 95% CI
    params = model.params
    conf = model.conf_int()
    conf.columns = ['2.5%', '97.5%']

    or_table = pd.DataFrame({
        'OR': np.exp(params),
        'CI_lower': np.exp(conf['2.5%']),
        'CI_upper': np.exp(conf['97.5%']),
        'p-value': model.pvalues
    }).sort_values(by='OR', ascending=False)

    print("\n📊 Logistic Regression Results (Odds Ratios) 📊")
    display(or_table)

    return model

def logistic_regression_individual(df, target_col, numerical_cols):
    """
    Run logistic regression for each column (numeric or categorical) against a binary target.
    Skips gracefully if a column is invalid or has no variation.
    """

    for col in numerical_cols:
        print(f"\n🔍 Logistic Regression for {col} vs {target_col} 🔍")

        if col not in df.columns:
            print(f"⚠️ Skipping {col}: column not in DataFrame")
            continue

        # Decide whether it is numerical or categorical
        if pd.api.types.is_numeric_dtype(df[col]):
            num_cols = [col]
            cat_cols = []
        else:
            num_cols = []
            cat_cols = [col]

        # 🚨 We no longer create the "combined" dataset here; that task is delegated to logistic_regression_analysis.
        model = logistic_regression_analysis(
            df=df,
            target_col=target_col,
            numerical_cols=num_cols,
            categorical_cols=cat_cols
        )

        if model is None:
            print(f"⚠️ Skipping {col}: no valid predictors after encoding/cleaning")
# %%