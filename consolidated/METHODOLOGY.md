# Pricing Comparison Methodology

## Overview

This document describes the methodology used to compare speech-to-text (STT) pricing across different deployment models: Direct APIs, Serverless GPU, and Fixed Infrastructure.

## The Challenge

STT services use different pricing units that make direct comparison difficult:

| Pricing Model | Unit | Examples |
|---------------|------|----------|
| Direct API | Per minute of audio | Deepgram, OpenAI, Google Cloud |
| Direct API | Per token | Soniox |
| Serverless GPU | Per compute second | Fal, Replicate, Groq |
| Fixed Infrastructure | Monthly rental | RunPod |

## Normalization Methodology

### Standard Unit: Cost per Audio Minute

All prices are converted to **USD per minute of audio transcribed**.

### Direct API Providers

For providers charging per minute (Deepgram, Voicegain, Google Cloud):
- **Use directly** — no conversion needed

For providers charging per token (OpenAI, Soniox):
- Use provider-stated estimates or calculate based on:
  - Average tokens per minute of audio
  - Typical audio-to-text ratios

### Serverless GPU Providers

For providers charging per compute second (Fal, Replicate, Groq, Fireworks, Baseten):

```
Cost per audio minute = (60 / realtime_factor) × cost_per_compute_second
```

Where:
- **realtime_factor** = How many times faster than real-time the model processes audio
  - Example: 250x means 1 minute of audio processes in 0.24 seconds
- **cost_per_compute_second** = Provider's per-second GPU charge

#### Realtime Factors Used

| Provider | Model | Realtime Factor | Source |
|----------|-------|-----------------|--------|
| Groq | Whisper Large v3 | 164x | [Artificial Analysis benchmark](https://artificialanalysis.ai) |
| Fal | Wizper (Whisper v3) | 250x | [Artificial Analysis / Fal announcement](https://x.com/ArtificialAnlys/status/1791529595566690582) |
| Fireworks | Whisper | 200x | Fireworks blog |
| Replicate | Whisper Large v3 | 50x (estimated) | Conservative estimate |
| Baseten | Whisper (optimized) | 1000x (claimed) | Baseten blog — verify independently |

#### Example Calculation: Fal Wizper

```
Cost per compute second: $0.00125
Realtime factor: 250x
Compute time for 1 min audio: 60 / 250 = 0.24 seconds
Cost per audio minute: 0.24 × $0.00125 = $0.00030
```

### Fixed Infrastructure

For GPU rental (RunPod):
- Monthly cost is **fixed regardless of usage**
- Cannot be expressed as per-minute cost
- Comparison requires specifying usage volume

## Usage Patterns

Costs are calculated for defined usage scenarios:

| Pattern | Description | Monthly Hours | Monthly Minutes |
|---------|-------------|---------------|-----------------|
| 1 | Casual User | 3 | 180 |
| 2 | Light Business User | 17 | 1,020 |
| 3 | Voice Typing Enthusiast | 65 | 3,900 |
| 4 | Professional Transcriptionist | 97 | 5,820 |
| 5 | Accessibility-Dependent User | 105 | 6,300 |
| 6 | Power User | 143 | 8,580 |
| 7 | Content Creator | 26 | 1,560 |
| 8 | Theoretical Maximum | 420 | 25,200 |

## Cost Formula

For API and Serverless providers:
```
Monthly cost = (monthly_minutes) × (cost_per_minute)
```

For Fixed Infrastructure:
```
Monthly cost = fixed_rental_fee (constant)
```

## Data Sources

- **Provider pricing pages** (December 2025)
- **Artificial Analysis benchmarks** for speed factors
- **Provider blogs** for performance claims

## Caveats and Limitations

1. **Speed factors vary** — Actual inference speed depends on:
   - Audio quality and complexity
   - File format and encoding
   - Server load and availability

2. **Pricing may change** — All data is point-in-time (December 2025)

3. **Quality not measured** — This analysis focuses on cost only; accuracy (WER) varies significantly between providers

4. **Hidden costs** — Some providers have:
   - Minimum charges
   - Egress fees
   - Storage costs
   - Rate limits requiring upgrades

5. **Baseten claims** — Their 1000x realtime factor is extraordinary and should be verified independently before making decisions based on it

## Recommendations

1. For **cost comparison**, use the normalized per-minute rates
2. For **budgeting**, use the usage pattern closest to your expected usage
3. For **production decisions**, also evaluate:
   - Accuracy (Word Error Rate)
   - Latency requirements
   - Feature set (diarization, punctuation, etc.)
   - API stability and support
