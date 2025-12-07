# STT Pricing Comparison: Usage Pattern 3 (Voice Typing Enthusiast)

## Usage Profile

| Metric | Value |
|--------|-------|
| Daily usage | 2-3 hours |
| Days per week | 5-6 |
| Monthly hours | **65 hours** |
| Monthly minutes | **3,900 minutes** |

This profile represents someone who uses voice input as their primary method for text creation—emails, documents, messaging, and notes throughout the workday.

---

## Pricing Model Categories

### 1. Fixed Infrastructure (GPU Rental)
- **Cost structure**: Fixed monthly fee regardless of usage
- **Best for**: Very high usage where per-minute costs exceed rental cost
- **Example**: RunPod at $151.20/month

### 2. Serverless GPU (Per-Second Compute)
- **Cost structure**: Pay for compute seconds used
- **Best for**: Variable usage, no cold start concerns
- **Example**: Replicate charging ~$0.0066 per minute of audio

### 3. API (Per-Minute/Token)
- **Cost structure**: Pay per minute of audio or tokens processed
- **Best for**: Straightforward pricing, managed infrastructure
- **Examples**: Deepgram, OpenAI, Google Cloud, Voicegain, Soniox

---

## Cost Comparison (65 hours/month)

### Ranked by Monthly Cost (Lowest to Highest)

| Rank | Provider | Model/Tier | Monthly Cost | 3-Month Cost |
|------|----------|------------|--------------|--------------|
| 1 | Voicegain | Offline Basic | $5.85 | $17.55 |
| 2 | Soniox | Async (file) | $6.50 | $19.51 |
| 3 | OpenAI | gpt-4o-mini-transcribe | $11.70 | $35.10 |
| 4 | Voicegain | Offline Enhanced | $11.70 | $35.10 |
| 5 | Deepgram | Nova-3 Monolingual | $16.77 | $50.31 |
| 6 | Deepgram | Whisper Large | $18.72 | $56.16 |
| 7 | Deepgram | Nova-3 Multilingual | $20.28 | $60.84 |
| 8 | OpenAI | gpt-4o-transcribe | $23.40 | $70.20 |
| 9 | Replicate | Whisper Large | $25.74 | $77.22 |
| 10 | Google Cloud | STT V2 Standard | $62.40 | $187.20 |
| 11 | RunPod | GPU Rental | $151.20 | $453.60 |

---

## Key Findings

### Most Economical Options

1. **Voicegain Offline Basic** at $5.85/month is the clear winner for raw cost
2. **Soniox Async** at $6.50/month is a close second
3. **OpenAI gpt-4o-mini-transcribe** at $11.70/month offers good quality at reasonable cost

### Break-Even Analysis: GPU Rental vs API

At $151.20/month for RunPod, you'd need to exceed the following usage to make GPU rental worthwhile:

| API Provider | Break-even Hours/Month |
|--------------|------------------------|
| Voicegain Offline Basic | 1,680 hours |
| Soniox Async | 1,512 hours |
| OpenAI gpt-4o-mini | 840 hours |
| Deepgram Nova-3 Mono | 586 hours |
| OpenAI gpt-4o-transcribe | 420 hours |

**Conclusion**: For Usage Pattern 3 (65 hours/month), GPU rental is **not cost-effective**. Even at the highest API prices, you'd need 5-25x more usage to justify fixed infrastructure.

### Serverless GPU (Replicate) Assessment

At $25.74/month, Replicate's serverless Whisper sits mid-pack. It offers:
- **Advantage**: No infrastructure management, scales to zero
- **Disadvantage**: More expensive than most dedicated STT APIs
- **Best use case**: When you need specific model control (fine-tuned Whisper, specific version)

---

## Quality vs Cost Trade-offs

| Tier | Options | Monthly Cost Range |
|------|---------|-------------------|
| **Budget** | Voicegain Basic, Soniox | $5.85 - $6.50 |
| **Mid-tier** | OpenAI mini, Voicegain Enhanced, Deepgram Nova | $11.70 - $20.28 |
| **Premium** | OpenAI gpt-4o-transcribe, Replicate | $23.40 - $25.74 |
| **Enterprise/High-volume** | Google Cloud, Fixed GPU | $62.40 - $151.20 |

---

## Recommendations for Usage Pattern 3

### Best Value
**Voicegain Offline Basic** or **Soniox Async** — both under $7/month with reasonable quality for voice typing.

### Best Balance (Quality + Cost)
**OpenAI gpt-4o-mini-transcribe** at $11.70/month — good accuracy from a trusted provider.

### Best Accuracy
**OpenAI gpt-4o-transcribe** at $23.40/month — premium model with diarization support.

### Avoid
- **RunPod GPU Rental** — makes no sense at this usage level ($151.20 vs $5.85-$23.40)
- **Google Cloud STT** — premium pricing without premium features for this use case

---

## Notes and Caveats

1. **Replicate pricing** is estimated from "$0.0066 per run" — actual costs depend on audio file length and compute time
2. **Soniox pricing** converted from token-based (~$0.10/hour) to per-minute estimate
3. **Quality varies** significantly between providers; cheapest isn't always best for production use
4. **Real-time vs batch** — streaming/real-time typically costs more than async/file-based processing
5. **Volume discounts** — Deepgram and others offer lower rates at higher tiers (Growth, Enterprise)
