# Work Order — Audio and Voice Capability Integration Study

Work order: PPP-UNSLOTH-AUDIO-INTEGRATION-001  
Status: SOURCE AUDIT — NO IMPLEMENTATION

## Pinned source observations

The pinned inference router defines audio generation, audio run, speech, transcription, translation, transcription status/capabilities, cancellation, analysis, audio input upload, catalog/search, voice CRUD and audio gallery operations. Studio-specific routes are mounted separately under /api/inference. The pinned audio workflow identifiers include speak, clone, edit, convert, music, separate and transcribe. The audio.cpp catalog classifies TTS, music, ASR and separation tasks with support statuses including supported, community, experimental, testing and wip.

Release notes name Kokoro and Qwen TTS / Qwen3-TTS. PocketTTS is not yet verified in the pinned static catalog/release excerpt.

## Study tasks

- Extract exact schemas and limits for each operation from pinned source/OpenAPI.
- Identify runtime engine and model repository/revision per task.
- Verify supported formats, sample rates, channels, durations and input byte caps.
- Test TTS, ASR, translation, music generation and stem separation independently.
- Verify output alignment and synchronization for stems.
- Review voice model licenses and voice asset terms.

## Voice-cloning restrictions

Cloning requires documented authorization from the source voice owner/performer. No impersonation or deceptive identity simulation. Without valid authorization, refuse the task. Record consent scope and retention/deletion rules. A UI acknowledgement is not proof of consent.

## Acceptance

No audio models downloaded or installed in this phase. Accept only after real local audio tests with licensed fixtures, playback/decode validation, output hashes, latency/resource metrics, offline verification and negative consent tests. Current status: NOT RUN.
