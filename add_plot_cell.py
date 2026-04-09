import json

notebook_path = 'c:/Users/okro/Desktop/montecarlo/monte_carlo_final_viva.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

source_lines = [
    "import matplotlib.pyplot as plt\n",
    "import seaborn as sns\n",
    "import pandas as pd\n",
    "\n",
    "def plot_case_distributions(case1_res, case2_res):\n",
    "    fig, axes = plt.subplots(1, 2, figsize=(14, 6))\n",
    "    \n",
    "    # Calculate percentages for Case 1\n",
    "    c1_counts = pd.Series(case1_res).value_counts(normalize=True) * 100\n",
    "    c1_counts = c1_counts.sort_index()\n",
    "    \n",
    "    sns.barplot(x=c1_counts.index, y=c1_counts.values, ax=axes[0], palette='viridis')\n",
    "    axes[0].set_title('Case 1: IND Bats First', fontsize=14)\n",
    "    axes[0].set_ylabel('Win Probability (%)', fontsize=12)\n",
    "    axes[0].set_ylim(0, 100)\n",
    "    for p in axes[0].patches:\n",
    "        axes[0].annotate(f'{p.get_height():.1f}%', (p.get_x() + p.get_width() / 2., p.get_height()), \\\n",
    "                         ha='center', va='bottom', fontsize=11, xytext=(0, 5), textcoords='offset points')\n",
    "        \n",
    "    # Calculate percentages for Case 2\n",
    "    c2_counts = pd.Series(case2_res).value_counts(normalize=True) * 100\n",
    "    c2_counts = c2_counts.sort_index()\n",
    "    \n",
    "    sns.barplot(x=c2_counts.index, y=c2_counts.values, ax=axes[1], palette='magma')\n",
    "    axes[1].set_title('Case 2: RSA Bats First', fontsize=14)\n",
    "    axes[1].set_ylabel('Win Probability (%)', fontsize=12)\n",
    "    axes[1].set_ylim(0, 100)\n",
    "    for p in axes[1].patches:\n",
    "        axes[1].annotate(f'{p.get_height():.1f}%', (p.get_x() + p.get_width() / 2., p.get_height()), \\\n",
    "                         ha='center', va='bottom', fontsize=11, xytext=(0, 5), textcoords='offset points')\n",
    "        \n",
    "    plt.suptitle('Match Outcome Probabilities: Case 1 vs Case 2', fontsize=16, y=1.05)\n",
    "    plt.tight_layout()\n",
    "    plt.show()\n",
    "\n",
    "# Call the function to plot distributions\n",
    "plot_case_distributions(case1_results, case2_results)\n"
]

new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": source_lines
}

# Replace the last cell if it's empty, else append
if len(nb['cells'][-1]['source']) == 0:
    nb['cells'][-1] = new_cell
else:
    nb['cells'].append(new_cell)

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Plotting cell written successfully!")
