#!/usr/bin/env python3
"""Generate STT pricing comparison charts with serverless GPU providers."""

import matplotlib.pyplot as plt
import numpy as np

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.facecolor'] = '#1a1a2e'
plt.rcParams['axes.facecolor'] = '#16213e'
plt.rcParams['axes.edgecolor'] = '#e94560'
plt.rcParams['axes.labelcolor'] = '#eaeaea'
plt.rcParams['text.color'] = '#eaeaea'
plt.rcParams['xtick.color'] = '#eaeaea'
plt.rcParams['ytick.color'] = '#eaeaea'
plt.rcParams['grid.color'] = '#0f3460'
plt.rcParams['font.size'] = 10

# Color mapping by type
def get_color(ptype):
    if 'Serverless' in ptype:
        return '#ffd93d'  # Yellow for serverless
    elif 'Infrastructure' in ptype:
        return '#ff6b6b'  # Red for fixed infrastructure
    else:
        return '#00d9ff'  # Cyan for API

# Data for Pattern 3 (65 hours/month) - sorted by cost
data_p3 = [
    ('Baseten*', 0.04, 'Serverless'),
    ('Groq', 0.27, 'Serverless'),
    ('Fal Wizper', 1.17, 'Serverless'),
    ('Fireworks', 1.17, 'Serverless'),
    ('Voicegain\nBasic', 5.85, 'API'),
    ('Replicate', 5.85, 'Serverless'),
    ('Soniox', 6.50, 'API'),
    ('OpenAI\nMini', 11.70, 'API'),
    ('Deepgram\nNova-3', 16.77, 'API'),
    ('OpenAI\nFull', 23.40, 'API'),
    ('Google\nCloud', 62.40, 'API'),
    ('RunPod\nGPU', 151.20, 'Infrastructure'),
]

# Data for Pattern 8 (420 hours/month) - sorted by cost
data_p8 = [
    ('Baseten*', 0.25, 'Serverless'),
    ('Groq', 1.76, 'Serverless'),
    ('Fal Wizper', 7.56, 'Serverless'),
    ('Fireworks', 7.56, 'Serverless'),
    ('Voicegain\nBasic', 37.80, 'API'),
    ('Replicate', 37.80, 'Serverless'),
    ('Soniox', 42.00, 'API'),
    ('OpenAI\nMini', 75.60, 'API'),
    ('Deepgram\nNova-3', 108.36, 'API'),
    ('OpenAI\nFull', 151.20, 'API'),
    ('RunPod\nGPU', 151.20, 'Infrastructure'),
    ('Google\nCloud', 403.20, 'API'),
]

# Chart 1: Pattern 3 Bar Chart
fig1, ax1 = plt.subplots(figsize=(14, 7))
providers_p3 = [d[0] for d in data_p3]
costs_p3 = [d[1] for d in data_p3]
colors_p3 = [get_color(d[2]) for d in data_p3]

bars1 = ax1.bar(providers_p3, costs_p3, color=colors_p3, edgecolor='white', linewidth=0.5)
ax1.set_xlabel('Provider', fontsize=12, fontweight='bold')
ax1.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
ax1.set_title('STT Monthly Costs: Voice Typing Enthusiast (65 hrs/month)', fontsize=14, fontweight='bold', pad=20)
ax1.set_yscale('log')  # Log scale to show the huge range

# Add value labels on bars
for bar, cost in zip(bars1, costs_p3):
    label = f'${cost:.2f}' if cost >= 1 else f'${cost:.2f}'
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() * 1.1,
             label, ha='center', va='bottom', fontsize=9, fontweight='bold')

# Legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor='#00d9ff', label='Direct API'),
                   Patch(facecolor='#ffd93d', label='Serverless GPU'),
                   Patch(facecolor='#ff6b6b', label='Fixed Infrastructure')]
ax1.legend(handles=legend_elements, loc='upper left', facecolor='#16213e', edgecolor='#e94560')

# Add note about Baseten
ax1.text(0.02, 0.02, '*Baseten claims 1000x realtime - verify independently',
         transform=ax1.transAxes, fontsize=8, style='italic', alpha=0.7)

plt.tight_layout()
plt.savefig('chart_pattern3_costs.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
plt.close()

# Chart 2: Pattern 8 Bar Chart
fig2, ax2 = plt.subplots(figsize=(14, 7))
providers_p8 = [d[0] for d in data_p8]
costs_p8 = [d[1] for d in data_p8]
colors_p8 = [get_color(d[2]) for d in data_p8]

bars2 = ax2.bar(providers_p8, costs_p8, color=colors_p8, edgecolor='white', linewidth=0.5)
ax2.set_xlabel('Provider', fontsize=12, fontweight='bold')
ax2.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
ax2.set_title('STT Monthly Costs: Theoretical Maximum (420 hrs/month)', fontsize=14, fontweight='bold', pad=20)
ax2.set_yscale('log')  # Log scale

for bar, cost in zip(bars2, costs_p8):
    label = f'${cost:.2f}' if cost >= 1 else f'${cost:.2f}'
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() * 1.1,
             label, ha='center', va='bottom', fontsize=9, fontweight='bold')

ax2.legend(handles=legend_elements, loc='upper left', facecolor='#16213e', edgecolor='#e94560')
ax2.text(0.02, 0.02, '*Baseten claims 1000x realtime - verify independently',
         transform=ax2.transAxes, fontsize=8, style='italic', alpha=0.7)

plt.tight_layout()
plt.savefig('chart_pattern8_costs.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
plt.close()

# Chart 3: Side-by-side comparison (key providers only)
fig3, ax3 = plt.subplots(figsize=(14, 7))

# Select key providers for comparison
providers_compare = ['Groq', 'Fal\nWizper', 'Voicegain\nBasic', 'Replicate', 'OpenAI\nMini', 'Deepgram\nNova-3', 'OpenAI\nFull', 'RunPod\nGPU']
costs_p3_compare = [0.27, 1.17, 5.85, 5.85, 11.70, 16.77, 23.40, 151.20]
costs_p8_compare = [1.76, 7.56, 37.80, 37.80, 75.60, 108.36, 151.20, 151.20]

x = np.arange(len(providers_compare))
width = 0.35

bars_p3 = ax3.bar(x - width/2, costs_p3_compare, width, label='Pattern 3 (65 hrs)', color='#00d9ff', edgecolor='white')
bars_p8 = ax3.bar(x + width/2, costs_p8_compare, width, label='Pattern 8 (420 hrs)', color='#e94560', edgecolor='white')

ax3.set_xlabel('Provider', fontsize=12, fontweight='bold')
ax3.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
ax3.set_title('STT Cost Comparison: Serverless GPU vs Direct API vs Fixed Infrastructure', fontsize=14, fontweight='bold', pad=20)
ax3.set_xticks(x)
ax3.set_xticklabels(providers_compare)
ax3.set_yscale('log')
ax3.legend(facecolor='#16213e', edgecolor='#e94560')

# Add value labels
for bar in bars_p3:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2, height * 1.15, f'${height:.1f}',
             ha='center', va='bottom', fontsize=8, color='#00d9ff')
for bar in bars_p8:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2, height * 1.15, f'${height:.1f}',
             ha='center', va='bottom', fontsize=8, color='#e94560')

plt.tight_layout()
plt.savefig('chart_comparison.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
plt.close()

# Chart 4: Price per minute comparison (the most interesting comparison)
fig4, ax4 = plt.subplots(figsize=(14, 7))

providers_ppm = ['Baseten*', 'Groq', 'Fal\nWizper', 'Fireworks', 'Voicegain\nBasic', 'Replicate', 'Soniox',
                 'OpenAI\nMini', 'Deepgram\nNova-3', 'Deepgram\nWhisper', 'OpenAI\nFull', 'Google\nCloud']
price_per_min = [0.00001, 0.00007, 0.00030, 0.00030, 0.0015, 0.00150, 0.00167,
                 0.003, 0.0043, 0.0048, 0.006, 0.016]
types_ppm = ['Serverless', 'Serverless', 'Serverless', 'Serverless', 'API', 'Serverless', 'API',
             'API', 'API', 'API', 'API', 'API']
colors_ppm = [get_color(t) for t in types_ppm]

bars4 = ax4.bar(providers_ppm, price_per_min, color=colors_ppm, edgecolor='white', linewidth=0.5)
ax4.set_xlabel('Provider', fontsize=12, fontweight='bold')
ax4.set_ylabel('Cost per Audio Minute (USD)', fontsize=12, fontweight='bold')
ax4.set_title('STT Price per Minute: Serverless GPU vs Direct API', fontsize=14, fontweight='bold', pad=20)
ax4.set_yscale('log')

for bar, cost in zip(bars4, price_per_min):
    label = f'${cost:.5f}' if cost < 0.001 else f'${cost:.4f}'
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() * 1.2,
             label, ha='center', va='bottom', fontsize=8, fontweight='bold', rotation=45)

ax4.legend(handles=legend_elements, loc='upper left', facecolor='#16213e', edgecolor='#e94560')
ax4.text(0.02, 0.02, '*Baseten claims 1000x realtime - verify independently',
         transform=ax4.transAxes, fontsize=8, style='italic', alpha=0.7)

plt.tight_layout()
plt.savefig('chart_price_per_minute.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
plt.close()

print("Charts generated successfully:")
print("  - chart_pattern3_costs.png")
print("  - chart_pattern8_costs.png")
print("  - chart_comparison.png")
print("  - chart_price_per_minute.png (NEW)")
