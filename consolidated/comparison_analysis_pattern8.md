# STT Pricing Comparison: Usage Pattern 8 (Theoretical Maximum)

## Usage Profile

| Metric | Value |
|--------|-------|
| Daily usage | 14 hours |
| Days per week | 7 |
| Monthly hours | **420 hours** |
| Monthly minutes | **25,200 minutes** |

This is an extreme hypothetical: someone transcribing virtually every waking moment. Useful as an upper bound for modeling infrastructure decisions.

---

## Cost Comparison (420 hours/month)

### Ranked by Monthly Cost (Lowest to Highest)

| Rank | Provider | Model/Tier | Monthly Cost | 3-Month Cost |
|------|----------|------------|--------------|--------------|
| 1 | Voicegain | Offline Basic | $37.80 | $113.40 |
| 2 | Soniox | Async (file) | $42.00 | $126.00 |
| 3 | OpenAI | gpt-4o-mini-transcribe | $75.60 | $226.80 |
| 4 | Voicegain | Offline Enhanced | $75.60 | $226.80 |
| 5 | Deepgram | Nova-3 Monolingual | $108.36 | $325.08 |
| 6 | Deepgram | Whisper Large | $120.96 | $362.88 |
| 7 | Deepgram | Nova-3 Multilingual | $131.04 | $393.12 |
| 8 | OpenAI | gpt-4o-transcribe | $151.20 | $453.60 |
| 9 | **RunPod** | **GPU Rental** | **$151.20** | **$453.60** |
| 10 | Replicate | Whisper Large | $166.32 | $498.96 |
| 11 | Google Cloud | STT V2 Standard | $403.20 | $1,209.60 |

---

## Key Findings

### GPU Rental Break-Even Point Reached

At 420 hours/month, **RunPod GPU rental becomes competitive**:

- **Ties with OpenAI gpt-4o-transcribe** at exactly $151.20/month
- **Beats** Replicate ($166.32) and Google Cloud ($403.20)
- **Still more expensive than** budget APIs (Voicegain, Soniox, OpenAI mini)

### When GPU Rental Makes Sense

| Comparison | GPU Rental ($151.20) | API Cost | Winner |
|------------|---------------------|----------|--------|
| vs Voicegain Basic | $151.20 | $37.80 | API by $113.40 |
| vs Soniox Async | $151.20 | $42.00 | API by $109.20 |
| vs OpenAI mini | $151.20 | $75.60 | API by $75.60 |
| vs Deepgram Nova-3 | $151.20 | $108.36 | API by $42.84 |
| vs OpenAI full | $151.20 | $151.20 | **TIE** |
| vs Replicate | $151.20 | $166.32 | **GPU by $15.12** |
| vs Google Cloud | $151.20 | $403.20 | **GPU by $252.00** |

### Infrastructure Decision Matrix

For 420 hours/month:

| Priority | Recommendation | Monthly Cost |
|----------|----------------|--------------|
| **Lowest cost** | Voicegain Offline Basic | $37.80 |
| **Best value** | Soniox or OpenAI mini | $42-76 |
| **Premium API** | Deepgram or OpenAI full | $108-151 |
| **Own infrastructure** | RunPod GPU | $151.20 |
| **Avoid** | Replicate, Google Cloud | $166-403 |

---

## Comparison: Pattern 3 vs Pattern 8

| Provider | Pattern 3 (65h) | Pattern 8 (420h) | Scaling Factor |
|----------|-----------------|------------------|----------------|
| Voicegain Basic | $5.85 | $37.80 | 6.5x |
| Soniox | $6.50 | $42.00 | 6.5x |
| OpenAI mini | $11.70 | $75.60 | 6.5x |
| Deepgram Nova-3 | $16.77 | $108.36 | 6.5x |
| OpenAI full | $23.40 | $151.20 | 6.5x |
| **RunPod GPU** | **$151.20** | **$151.20** | **1.0x** |

**Key insight**: API costs scale linearly (6.5x usage = 6.5x cost), while fixed infrastructure remains constant. At extreme usage levels, the economics shift dramatically.

---

## Recommendations for Usage Pattern 8

### Best Value (Cost Only)
**Voicegain Offline Basic** at $37.80/month — 75% cheaper than GPU rental.

### Best Balance (Quality + Cost)
**OpenAI gpt-4o-mini-transcribe** at $75.60/month — half the cost of GPU rental with good quality.

### When to Choose GPU Rental
- You need specific model control or fine-tuning
- You're comparing against premium APIs ($0.006+/min)
- You value independence from third-party API providers
- You expect usage to exceed 600+ hours/month

### Infrastructure Cost Crossover

To make RunPod GPU rental ($151.20/month) the cheapest option, you'd need:

| API Provider | Crossover Hours/Month |
|--------------|----------------------|
| Voicegain Basic | 1,680 hours (impossible - only 744h in a month) |
| Soniox | 1,512 hours (impossible) |
| OpenAI mini | 840 hours (impossible) |
| Deepgram Nova-3 | 586 hours (exceeds 24/7) |
| OpenAI full | **420 hours** (Pattern 8 exactly) |

**Conclusion**: Even at theoretical maximum usage, GPU rental only beats the most expensive APIs. Budget APIs remain more cost-effective at any realistic usage level.

---

## Notes

1. RunPod's advantage is **unlimited transcription** — if you truly need 420+ hours/month of specific model access, it becomes viable
2. For most users, even heavy ones, API pricing remains more economical
3. GPU rental makes more sense when you need **control** (fine-tuning, specific models, data privacy) rather than pure cost savings
