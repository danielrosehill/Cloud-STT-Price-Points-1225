# OpenAI STT Pricing Notes

Open AI now offers four different endpoints capable of speech to text:

- Whisper (its classic STT) model 
- GPT 4o Transcribe 
- GPT 4o Transcribe Diarize (diarised transcription) 
- GPT 4o Mini Transcribe (cost efficient transcription)  

Whisper is OpenAI's foundational dedicated speech to text model. GPT4o endpoints are multimodal models. 

These endpoints can process text accompanying the audio binaries. 

For multimodal transcription, this can be very useful for adding small instructions to guide the transcription in the form of directive prompts like "transcribe this while omiting filler words."

The billing chain for speech to text for the multimodal models looks like this:

If user does not provide a text prompt:

- User is billed input tokens for audio 
- User is billed output tokens for text 

If user provides a text prompt in addition to an audio binary:

- User is billed input tokens for text 
- User is billed input tokens for audio 
- User is billed output tokens for text 

It is worth remembering, however, that costs associated with textual inputs are likely to be negligible. 

The estimated cost for Transcribe and Transcribe Diarize (multimodal) is $0.006/minute. This is currently the exact same as Whisper. Transcription cost for mini Transcribe is $0.003/minute - half the cost of Whisper.