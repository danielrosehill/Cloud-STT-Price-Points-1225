# Cloud Speech-to-Text (STT) Pricing Comparison

Point-in-time analysis (December 2025) comparing speech-to-text API pricing across direct APIs, serverless GPU, and dedicated GPU inference.

## Key Finding

**Serverless GPU providers offer dramatically lower costs than direct APIs** due to high realtime factors (164x-250x). Groq, DeepInfra, and Fal Wizper are 40-80x cheaper than traditional API providers like OpenAI and Deepgram. DeepInfra's whisper-large-v3-turbo at $0.0002/min is a strong new contender.

---

## Deployment Models

| Model | Description | Examples |
|-------|-------------|----------|
| **Serverless GPU** | Pay per compute second, high realtime factor | Groq, DeepInfra, Fal, Fireworks, Replicate |
| **Direct API** | Pay per minute/token of audio | OpenAI, Deepgram, Google Cloud, Voicegain |
| **Fixed Infrastructure** | Monthly rental fee | RunPod GPU pods |

---

## Cost Comparison Charts

### Price Per Minute (All Providers)

![Price Per Minute](consolidated/chart_price_per_minute.png)

### Usage Patterns Overview

![Usage Patterns](consolidated/chart_usage_patterns.png)

### Cost Scaling: Serverless vs API vs Fixed

![Cost Scaling](consolidated/chart_cost_scaling.png)

### All User Profiles Comparison

![All User Profiles](consolidated/chart_all_user_profiles.png)

---

## Per-Pattern Charts

| Pattern | Chart |
|---------|-------|
| Pattern 1: Casual User (3 hrs/mo) | [chart_pattern1.png](consolidated/chart_pattern1.png) |
| Pattern 2: Light Business (17 hrs/mo) | [chart_pattern2.png](consolidated/chart_pattern2.png) |
| Pattern 3: Voice Typing Enthusiast (65 hrs/mo) | [chart_pattern3.png](consolidated/chart_pattern3.png) |
| Pattern 4: Professional Transcriptionist (97 hrs/mo) | [chart_pattern4.png](consolidated/chart_pattern4.png) |
| Pattern 5: Accessibility User (105 hrs/mo) | [chart_pattern5.png](consolidated/chart_pattern5.png) |
| Pattern 6: Power User (143 hrs/mo) | [chart_pattern6.png](consolidated/chart_pattern6.png) |
| Pattern 7: Content Creator (26 hrs/mo) | [chart_pattern7.png](consolidated/chart_pattern7.png) |
| Pattern 8: Theoretical Maximum (420 hrs/mo) | [chart_pattern8.png](consolidated/chart_pattern8.png) |

---

## Pricing Summary Table

### Monthly Costs by Usage Pattern

| Provider | Type | $/min | 65 hrs/mo | 420 hrs/mo |
|----------|------|-------|-----------|------------|
| Baseten* | Serverless | $0.00001 | $0.04 | $0.25 |
| Groq | Serverless | $0.00007 | $0.27 | $1.76 |
| DeepInfra Turbo | Serverless | $0.00020 | $0.78 | $5.04 |
| Fal Wizper | Serverless | $0.00030 | $1.17 | $7.56 |
| DeepInfra Large | Serverless | $0.00045 | $1.76 | $11.34 |
| Fireworks Turbo | Serverless | $0.0009 | $3.51 | $22.68 |
| DeepInfra Voxtral Mini | Serverless | $0.001 | $3.90 | $25.20 |
| Fireworks Large | Serverless | $0.0015 | $5.85 | $37.80 |
| Voicegain Basic | API | $0.0015 | $5.85 | $37.80 |
| Replicate | Serverless | $0.0015 | $5.85 | $37.80 |
| Soniox | API | $0.0017 | $6.50 | $42.00 |
| DeepInfra Voxtral | Serverless | $0.003 | $11.70 | $75.60 |
| OpenAI Mini | API | $0.003 | $11.70 | $75.60 |
| Fireworks Stream v1 | Serverless | $0.0032 | $12.48 | $80.64 |
| Fireworks Stream v2 | Serverless | $0.0035 | $13.65 | $88.20 |
| Deepgram Nova-3 | API | $0.0043 | $16.77 | $108.36 |
| OpenAI Full | API | $0.006 | $23.40 | $151.20 |
| Google Cloud | API | $0.016 | $62.40 | $403.20 |
| **RunPod GPU** | Fixed | N/A | **$151.20** | **$151.20** |

*\*Baseten claims 1000x realtime - verify independently*

### Key Insights

- **Cost leaders**: Groq ($0.00007/min) and DeepInfra Turbo ($0.0002/min) are 15-85x cheaper than direct APIs
- **New contender**: DeepInfra offers excellent value with whisper-v3-turbo at $0.0002/min and Voxtral models
- **Fireworks options**: Whisper V3 Turbo ($0.0009/min) and streaming ASR for real-time use cases
- **Best traditional API**: Voicegain Offline Basic at $0.0015/min
- **OpenAI balance**: gpt-4o-mini-transcribe offers quality at $0.003/min
- **GPU rental break-even**: Only makes sense at 400+ hrs/month vs premium APIs
- **Avoid for cost**: Google Cloud STT ($0.016/min) - 80x more expensive than DeepInfra Turbo

---

## Methodology

See [consolidated/METHODOLOGY.md](consolidated/METHODOLOGY.md) for the full methodology, including:

- How serverless GPU pricing is converted to per-minute costs
- Realtime factors used for each provider
- Usage pattern definitions
- Data sources and caveats

### Key Formula for Serverless GPU

```
Cost per audio minute = (60 / realtime_factor) × cost_per_compute_second
```

| Provider | Realtime Factor | Source |
|----------|-----------------|--------|
| Groq | 164x | Artificial Analysis benchmark |
| Fal Wizper | 250x | Artificial Analysis |
| Fireworks | 200x | Fireworks blog |
| Replicate | 50x (est) | Conservative estimate |
| Baseten | 1000x (claimed) | Baseten blog |

---

## Usage Patterns

| Pattern | Description | Monthly Hours |
|---------|-------------|---------------|
| 1. Casual User | Occasional voice notes | 3 hrs |
| 2. Light Business | Meeting notes, email dictation | 17 hrs |
| 3. Voice Enthusiast | Primary input method | 65 hrs |
| 4. Professional | Job involves transcription | 97 hrs |
| 5. Accessibility | Relies on STT due to disability | 105 hrs |
| 6. Power User | Heavy daily workflow | 143 hrs |
| 7. Content Creator | Podcast/video transcription | 26 hrs |
| 8. Theoretical Max | All waking hours | 420 hrs |

---

## Repository Structure

```
.
├── README.md
├── data/
│   ├── tabulated/                    # Raw pricing CSVs per provider
│   │   ├── serverless_gpu_pricing.csv
│   │   └── ...
│   └── screenshots/                  # Provider pricing page screenshots
├── scenarios/
│   ├── usage_patterns.md             # User profile definitions
│   └── usage_patterns.csv
├── consolidated/
│   ├── METHODOLOGY.md                # Pricing comparison methodology
│   ├── generate_all_charts.py        # Chart generation script
│   ├── chart_pattern1.png ... chart_pattern8.png
│   ├── chart_price_per_minute.png
│   ├── chart_usage_patterns.png
│   ├── chart_all_user_profiles.png
│   └── chart_cost_scaling.png
└── pricing.md
```

---

## Data Sources

Pricing data collected December 2025:

- [OpenAI API Pricing](https://openai.com/api/pricing/)
- [Deepgram Pricing](https://deepgram.com/pricing)
- [DeepInfra Pricing](https://deepinfra.com/pricing)
- [Google Cloud Speech-to-Text](https://cloud.google.com/speech-to-text/pricing)
- [Voicegain Pricing](https://www.voicegain.ai/pricing)
- [Soniox Pricing](https://soniox.com/pricing)
- [Fal.ai Pricing](https://fal.ai/pricing)
- [Groq Pricing](https://groq.com/pricing/)
- [Replicate Pricing](https://replicate.com/pricing)
- [Fireworks AI](https://fireworks.ai/pricing)
- [Baseten](https://www.baseten.co/pricing)
- [RunPod](https://www.runpod.io/pricing)
- [OpenRouter](https://openrouter.ai/models) (multimodal audio models)
- [Artificial Analysis Benchmarks](https://artificialanalysis.ai/speech-to-text)

---

## License

Data compiled for personal research purposes.
