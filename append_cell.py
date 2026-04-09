import json

notebook_path = 'c:/Users/okro/Desktop/montecarlo/monte_carlo_final_viva.ipynb'

with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# The new code cell source
source_lines = [
    "import seaborn as sns\n",
    "import scipy.stats as stats\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(12, 6))\n",
    "\n",
    "# Plot normalized histogram (density=True)\n",
    "sns.histplot(simulated_scores, bins=30, stat='density', color='#2196F3', edgecolor='white', alpha=0.5, label='Empirical Density')\n",
    "\n",
    "# Plot KDE (Kernel Density Estimate)\n",
    "sns.kdeplot(simulated_scores, color='#FF5722', linewidth=2, label='KDE (Probability Density)')\n",
    "\n",
    "# Fit and plot Normal Distribution\n",
    "mu, std = np.mean(simulated_scores), np.std(simulated_scores)\n",
    "x = np.linspace(min(simulated_scores), max(simulated_scores), 100)\n",
    "p = stats.norm.pdf(x, mu, std)\n",
    "ax.plot(x, p, color='#4CAF50', linewidth=2, linestyle='--', label=f'Normal Fit ($\\mu={mu:.1f}$, $\\sigma={std:.1f}$)')\n",
    "\n",
    "ax.set_xlabel('Total Innings Score', fontsize=13)\n",
    "ax.set_ylabel('Probability Density', fontsize=13)\n",
    "ax.set_title(f'Probability Distribution of India Projected T20I Score\\n({N_SIMS} simulations)', fontsize=14)\n",
    "ax.legend(fontsize=12)\n",
    "ax.grid(axis='y', alpha=0.3)\n",
    "\n",
    "plt.tight_layout()\n",
    "plt.savefig('probability_distribution.png', dpi=150, bbox_inches='tight')\n",
    "plt.show()\n",
    "print('Probability distribution plot saved as probability_distribution.png')\n"
]

new_cell = {
    "cell_type": "code",
    "execution_count": None,
    "metadata": {},
    "outputs": [],
    "source": source_lines
}

nb['cells'].insert(len(nb['cells']) - 1, new_cell)

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Injected via json successfully")
