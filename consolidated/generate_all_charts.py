#!/usr/bin/env python3
"""Generate comprehensive STT pricing comparison charts for all usage patterns."""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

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

# Legend elements
legend_elements = [
    Patch(facecolor='#00d9ff', label='Direct API'),
    Patch(facecolor='#ffd93d', label='Serverless GPU'),
    Patch(facecolor='#ff6b6b', label='Fixed Infrastructure')
]

# Usage patterns (monthly hours)
usage_patterns = {
    1: {'name': 'Casual User', 'hours': 3, 'description': 'Light voice notes'},
    2: {'name': 'Light Business', 'hours': 17, 'description': 'Meeting notes & email'},
    3: {'name': 'Voice Typing Enthusiast', 'hours': 65, 'description': 'Primary input method'},
    4: {'name': 'Professional Transcriptionist', 'hours': 97, 'description': 'Job transcription'},
    5: {'name': 'Accessibility User', 'hours': 105, 'description': 'Essential tool'},
    6: {'name': 'Power User', 'hours': 143, 'description': 'Heavy daily usage'},
    7: {'name': 'Content Creator', 'hours': 26, 'description': 'Podcast/video'},
    8: {'name': 'Theoretical Maximum', 'hours': 420, 'description': 'All waking hours'},
}

# Provider pricing (cost per minute)
providers = {
    'Baseten*': {'price': 0.00001, 'type': 'Serverless', 'note': 'Claimed 1000x'},
    'Groq': {'price': 0.00007, 'type': 'Serverless', 'note': '164x realtime'},
    'DeepInfra Turbo': {'price': 0.00020, 'type': 'Serverless', 'note': 'whisper-v3-turbo'},
    'Fal Wizper': {'price': 0.00030, 'type': 'Serverless', 'note': '250x realtime'},
    'DeepInfra Large': {'price': 0.00045, 'type': 'Serverless', 'note': 'whisper-v3'},
    'Fireworks Turbo': {'price': 0.0009, 'type': 'Serverless', 'note': 'Whisper V3 Turbo'},
    'DeepInfra Voxtral Mini': {'price': 0.001, 'type': 'Serverless', 'note': 'Voxtral-3B'},
    'Fireworks Large': {'price': 0.0015, 'type': 'Serverless', 'note': 'Whisper V3 Large'},
    'Voicegain Basic': {'price': 0.0015, 'type': 'API', 'note': 'Offline tier'},
    'Replicate': {'price': 0.00150, 'type': 'Serverless', 'note': 'Est 50x'},
    'Soniox': {'price': 0.00167, 'type': 'API', 'note': 'Token-based'},
    'DeepInfra Voxtral': {'price': 0.003, 'type': 'Serverless', 'note': 'Voxtral-24B'},
    'OpenAI Mini': {'price': 0.003, 'type': 'API', 'note': 'gpt-4o-mini'},
    'Voicegain Enhanced': {'price': 0.003, 'type': 'API', 'note': 'Better accuracy'},
    'Fireworks Stream v1': {'price': 0.0032, 'type': 'Serverless', 'note': 'Streaming ASR'},
    'Fireworks Stream v2': {'price': 0.0035, 'type': 'Serverless', 'note': 'Streaming ASR v2'},
    'Deepgram Nova-3': {'price': 0.0043, 'type': 'API', 'note': 'Monolingual'},
    'Deepgram Whisper': {'price': 0.0048, 'type': 'API', 'note': 'Hosted Whisper'},
    'OpenAI Full': {'price': 0.006, 'type': 'API', 'note': 'gpt-4o-transcribe'},
    'Google Cloud': {'price': 0.016, 'type': 'API', 'note': 'STT V2'},
}

RUNPOD_MONTHLY = 151.20  # Fixed cost

def calculate_monthly_cost(price_per_min, monthly_hours):
    """Calculate monthly cost from per-minute price and monthly hours."""
    return price_per_min * monthly_hours * 60

def generate_pattern_chart(pattern_id, save_dir='.'):
    """Generate bar chart for a specific usage pattern."""
    pattern = usage_patterns[pattern_id]
    monthly_hours = pattern['hours']
    monthly_minutes = monthly_hours * 60

    # Calculate costs and sort
    data = []
    for name, info in providers.items():
        cost = calculate_monthly_cost(info['price'], monthly_hours)
        data.append((name, cost, info['type']))

    # Add RunPod (fixed cost)
    data.append(('RunPod GPU', RUNPOD_MONTHLY, 'Infrastructure'))

    # Sort by cost
    data.sort(key=lambda x: x[1])

    names = [d[0] for d in data]
    costs = [d[1] for d in data]
    colors = [get_color(d[2]) for d in data]

    fig, ax = plt.subplots(figsize=(14, 7))
    bars = ax.bar(names, costs, color=colors, edgecolor='white', linewidth=0.5)

    ax.set_xlabel('Provider', fontsize=12, fontweight='bold')
    ax.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
    ax.set_title(f'Pattern {pattern_id}: {pattern["name"]} ({monthly_hours} hrs/month)\n{pattern["description"]}',
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_yscale('log')

    # Rotate x labels for readability
    plt.xticks(rotation=45, ha='right')

    # Add value labels
    for bar, cost in zip(bars, costs):
        label = f'${cost:.2f}' if cost >= 0.10 else f'${cost:.3f}'
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() * 1.15,
                label, ha='center', va='bottom', fontsize=8, fontweight='bold')

    ax.legend(handles=legend_elements, loc='upper left', facecolor='#16213e', edgecolor='#e94560')
    ax.text(0.02, 0.02, '*Baseten claims 1000x realtime - verify independently',
            transform=ax.transAxes, fontsize=8, style='italic', alpha=0.7)

    plt.tight_layout()
    plt.savefig(f'{save_dir}/chart_pattern{pattern_id}.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
    plt.close()
    print(f"  Generated: chart_pattern{pattern_id}.png")

def generate_user_profiles_chart(save_dir='.'):
    """Generate chart comparing all user profiles across selected providers."""
    # Select key providers for comparison (including new DeepInfra and Fireworks options)
    selected_providers = ['Groq', 'DeepInfra Turbo', 'Fireworks Turbo', 'OpenAI Mini', 'Deepgram Nova-3', 'OpenAI Full']

    fig, ax = plt.subplots(figsize=(16, 9))

    x = np.arange(len(selected_providers))
    width = 0.10
    n_patterns = len(usage_patterns)

    # Color gradient for patterns
    pattern_colors = plt.cm.viridis(np.linspace(0.2, 0.9, n_patterns))

    for i, (pid, pattern) in enumerate(usage_patterns.items()):
        costs = []
        for pname in selected_providers:
            pinfo = providers[pname]
            cost = calculate_monthly_cost(pinfo['price'], pattern['hours'])
            costs.append(cost)

        offset = (i - n_patterns/2 + 0.5) * width
        bars = ax.bar(x + offset, costs, width, label=f"P{pid}: {pattern['name']} ({pattern['hours']}h)",
                      color=pattern_colors[i], edgecolor='white', linewidth=0.3)

    ax.set_xlabel('Provider', fontsize=12, fontweight='bold')
    ax.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
    ax.set_title('STT Monthly Costs Across All User Profiles', fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(selected_providers)
    ax.set_yscale('log')
    ax.legend(loc='upper left', facecolor='#16213e', edgecolor='#e94560', fontsize=8, ncol=2)

    plt.tight_layout()
    plt.savefig(f'{save_dir}/chart_all_user_profiles.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
    plt.close()
    print("  Generated: chart_all_user_profiles.png")

def generate_price_per_minute_chart(save_dir='.'):
    """Generate bar chart showing per-minute pricing across all providers."""
    # Sort providers by price
    sorted_providers = sorted(providers.items(), key=lambda x: x[1]['price'])

    names = [p[0] for p in sorted_providers]
    prices = [p[1]['price'] for p in sorted_providers]
    types = [p[1]['type'] for p in sorted_providers]
    colors = [get_color(t) for t in types]

    fig, ax = plt.subplots(figsize=(14, 7))
    bars = ax.bar(names, prices, color=colors, edgecolor='white', linewidth=0.5)

    ax.set_xlabel('Provider', fontsize=12, fontweight='bold')
    ax.set_ylabel('Cost per Audio Minute (USD)', fontsize=12, fontweight='bold')
    ax.set_title('STT Price per Minute: Serverless GPU vs Direct API', fontsize=14, fontweight='bold', pad=20)
    ax.set_yscale('log')
    plt.xticks(rotation=45, ha='right')

    for bar, price in zip(bars, prices):
        label = f'${price:.5f}' if price < 0.001 else f'${price:.4f}'
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() * 1.3,
                label, ha='center', va='bottom', fontsize=8, fontweight='bold', rotation=30)

    ax.legend(handles=legend_elements, loc='upper left', facecolor='#16213e', edgecolor='#e94560')
    ax.text(0.02, 0.02, '*Baseten claims 1000x realtime - verify independently',
            transform=ax.transAxes, fontsize=8, style='italic', alpha=0.7)

    plt.tight_layout()
    plt.savefig(f'{save_dir}/chart_price_per_minute.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
    plt.close()
    print("  Generated: chart_price_per_minute.png")

def generate_usage_patterns_overview(save_dir='.'):
    """Generate chart showing all usage patterns (hours/month)."""
    names = [f"P{pid}: {p['name']}" for pid, p in usage_patterns.items()]
    hours = [p['hours'] for p in usage_patterns.values()]

    fig, ax = plt.subplots(figsize=(12, 7))

    # Color by intensity
    colors = plt.cm.plasma(np.linspace(0.2, 0.9, len(hours)))

    bars = ax.barh(names, hours, color=colors, edgecolor='white', linewidth=0.5)

    ax.set_xlabel('Monthly Hours', fontsize=12, fontweight='bold')
    ax.set_ylabel('Usage Pattern', fontsize=12, fontweight='bold')
    ax.set_title('STT Usage Patterns: Monthly Audio Hours', fontsize=14, fontweight='bold', pad=20)

    for bar, h in zip(bars, hours):
        ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height()/2,
                f'{h}h', ha='left', va='center', fontsize=10, fontweight='bold')

    ax.set_xlim(0, max(hours) * 1.15)
    plt.tight_layout()
    plt.savefig(f'{save_dir}/chart_usage_patterns.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
    plt.close()
    print("  Generated: chart_usage_patterns.png")

def generate_serverless_vs_api_comparison(save_dir='.'):
    """Generate chart showing serverless GPU advantage across usage levels."""
    # Select representative providers
    api_provider = ('OpenAI Mini', providers['OpenAI Mini'])
    serverless_provider = ('Groq', providers['Groq'])
    deepinfra_provider = ('DeepInfra Turbo', providers['DeepInfra Turbo'])

    hours_range = np.array([3, 17, 26, 65, 97, 105, 143, 420])

    api_costs = [calculate_monthly_cost(api_provider[1]['price'], h) for h in hours_range]
    serverless_costs = [calculate_monthly_cost(serverless_provider[1]['price'], h) for h in hours_range]
    deepinfra_costs = [calculate_monthly_cost(deepinfra_provider[1]['price'], h) for h in hours_range]
    runpod_costs = [RUNPOD_MONTHLY] * len(hours_range)

    fig, ax = plt.subplots(figsize=(12, 7))

    ax.plot(hours_range, api_costs, 'o-', color='#00d9ff', linewidth=2, markersize=8, label='OpenAI Mini (API)')
    ax.plot(hours_range, serverless_costs, 's-', color='#ffd93d', linewidth=2, markersize=8, label='Groq (Serverless)')
    ax.plot(hours_range, deepinfra_costs, 'd-', color='#9b59b6', linewidth=2, markersize=8, label='DeepInfra Turbo')
    ax.plot(hours_range, runpod_costs, '^--', color='#ff6b6b', linewidth=2, markersize=8, label='RunPod (Fixed)')

    ax.set_xlabel('Monthly Usage (Hours)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Monthly Cost (USD)', fontsize=12, fontweight='bold')
    ax.set_title('Cost Scaling: Serverless GPU vs API vs Fixed Infrastructure', fontsize=14, fontweight='bold', pad=20)
    ax.set_yscale('log')
    ax.legend(facecolor='#16213e', edgecolor='#e94560')

    # Add usage pattern labels
    for h, api_c in zip(hours_range, api_costs):
        pattern_name = next(p['name'] for p in usage_patterns.values() if p['hours'] == h)
        ax.annotate(pattern_name, (h, api_c), textcoords="offset points",
                    xytext=(0, 10), ha='center', fontsize=7, alpha=0.8)

    plt.tight_layout()
    plt.savefig(f'{save_dir}/chart_cost_scaling.png', dpi=150, bbox_inches='tight', facecolor='#1a1a2e')
    plt.close()
    print("  Generated: chart_cost_scaling.png")

def main():
    save_dir = '.'
    print("Generating STT pricing comparison charts...")
    print()

    # Generate charts for all 8 usage patterns
    print("Generating per-pattern charts:")
    for pattern_id in usage_patterns.keys():
        generate_pattern_chart(pattern_id, save_dir)

    print()
    print("Generating overview charts:")
    generate_usage_patterns_overview(save_dir)
    generate_price_per_minute_chart(save_dir)
    generate_user_profiles_chart(save_dir)
    generate_serverless_vs_api_comparison(save_dir)

    print()
    print("Done! Generated charts:")
    print("  - chart_pattern1.png through chart_pattern8.png (individual patterns)")
    print("  - chart_usage_patterns.png (all patterns overview)")
    print("  - chart_price_per_minute.png (per-minute pricing)")
    print("  - chart_all_user_profiles.png (all patterns vs providers)")
    print("  - chart_cost_scaling.png (serverless vs API scaling)")

if __name__ == '__main__':
    main()
