# Consolidated STT Pricing Comparison

This folder contains cross-provider pricing comparisons for speech-to-text services, comparing three deployment models:

1. **Fixed Infrastructure** — GPU rental (RunPod)
2. **Serverless GPU** — Per-second compute (Replicate)
3. **API Services** — Per-minute/token pricing (OpenAI, Deepgram, Google, Voicegain, Soniox)

## Files

| File | Description |
|------|-------------|
| [stt_comparison_pattern3.csv](stt_comparison_pattern3.csv) | Cost data for Voice Typing Enthusiast (65 hrs/month) |
| [comparison_analysis.md](comparison_analysis.md) | Full analysis for Pattern 3 |
| [stt_comparison_pattern8.csv](stt_comparison_pattern8.csv) | Cost data for Theoretical Maximum (420 hrs/month) |
| [comparison_analysis_pattern8.md](comparison_analysis_pattern8.md) | Full analysis for Pattern 8 |

## Quick Reference

### Monthly Costs by Provider

| Provider | Model | Pattern 3 (65h) | Pattern 8 (420h) |
|----------|-------|-----------------|------------------|
| Voicegain | Offline Basic | $5.85 | $37.80 |
| Soniox | Async | $6.50 | $42.00 |
| OpenAI | gpt-4o-mini-transcribe | $11.70 | $75.60 |
| Voicegain | Offline Enhanced | $11.70 | $75.60 |
| Deepgram | Nova-3 Mono | $16.77 | $108.36 |
| Deepgram | Whisper Large | $18.72 | $120.96 |
| OpenAI | gpt-4o-transcribe | $23.40 | $151.20 |
| Replicate | Whisper Large | $25.74 | $166.32 |
| Google Cloud | STT V2 | $62.40 | $403.20 |
| **RunPod** | **GPU Rental** | **$151.20** | **$151.20** |

### Key Takeaways

1. **GPU rental is overkill for most users** — Even at theoretical maximum usage (420h/month), budget APIs are 4x cheaper
2. **API scaling is linear** — Usage Pattern 8 is 6.5x Pattern 3, costs scale identically
3. **Infrastructure breakeven** — RunPod only matches OpenAI's premium API at 420h/month; never beats budget options
4. **Best value** — Voicegain Offline Basic and Soniox Async are consistently cheapest
5. **Best balance** — OpenAI gpt-4o-mini-transcribe offers good quality at reasonable cost
