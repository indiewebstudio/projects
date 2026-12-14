# AI No Filter

AI No Filter is a browser AI playground for trying small models on your own device. It combines speech generation, English transcription, character conversations, webcam games and focused image, text and audio experiments.

[Official website](https://ainofilter.com/) · [Product directory](../../README.md)

Reviewed 2026-12-14 from local source. **Live deployment and end-to-end operation have not been verified.**

## Choose a starting point

For a voiceover, open TTS Studio, choose a voice and model, review the download requirement, enter your script and generate speech. Download the combined WAV when the result is ready. TTS language options are separate from the English site interface.

For subtitles, use Speech to Text with an English recording. Start with a smaller checkpoint, review the transcript and export SRT or VTT. If you need to explore multilingual recognition, use the Lab experiment; it is a separate interface with different checkpoints.

## A practical privacy pass for a photo

Open Face Blur in Mini AI Lab and select the image. Let the detector propose regions, inspect the picture for missed faces, then manually add a region or remove an incorrect detection before downloading PNG. Automated detection is an aid; it cannot certify that an image is anonymous.

## Camera games and conversations

Camera tools request webcam access after Start. Gesture Magic responds to held hand signs; Balloon Pop uses fingertip tracking; Air Drawing records a pinch gesture as a path. Face and pose activities use landmarks rather than medical measurements.

AI Personas offers built-in and custom characters. A compatible WebGPU device is required, and conversations are kept in the current browser. Treat generated replies as fictional model output.

## Questions specific to this playground

**Does local AI work without the internet?** Model caches may speed up a later run, but initial page, runtime and model loading needs network access. Browser cache retention is not guaranteed.

**Does every tool accept the same languages?** No. Voice selection and each recognition checkpoint determine language coverage. English-only transcription and multilingual Lab recognition should not be confused.

**Were the existing test reports rerun?** No. The repository includes historical test results, including limitations on browser and real-device coverage. They are supporting context, not a new verification result.

## Capabilities in the reviewed source

- Speech generation with selectable voices and WAV export.
- Dedicated English transcription with timestamp and subtitle export.
- Character conversations saved in browser IndexedDB, with custom character support.
- Eight webcam games and effects using hand, face, pose or segmentation models.
- Nine Mini AI Lab tools for image, text and audio experiments.

## Tool directory

These URLs are defined by the reviewed source; they have not been HTTP checked. Entries describe implemented pages, not a guarantee of deployed availability.

### Speech

| Tool | Purpose |
| --- | --- |
| [TTS Studio](https://ainofilter.com/tts/) | Generate speech from text and download a combined WAV file. |
| [Speech to Text](https://ainofilter.com/stt/) | Transcribe English recordings with English-only Whisper models. |

### Conversation

| Tool | Purpose |
| --- | --- |
| [AI Personas](https://ainofilter.com/personas/) | Chat with original or custom characters using an on-device language model. |

### Camera games and effects

| Tool | Purpose |
| --- | --- |
| [Gesture Magic](https://ainofilter.com/camera/gesture-magic/) | Show a thumbs-up, victory sign, open palm or fist to your webcam and watch confetti, stars and particles react in real time. |
| [Rock Paper Scissors](https://ainofilter.com/camera/rock-paper-scissors/) | Play rock paper scissors against the computer with your hand in front of the webcam — no mouse or keyboard needed once the game starts. |
| [Mimic Challenge](https://ainofilter.com/camera/mimic-challenge/) | Smile, blink, open your mouth or raise your eyebrows on cue. A face-tracking game that scores your expressions in real time. |
| [Pose Game](https://ainofilter.com/camera/pose-game/) | Reach for targets or do hands-up reps in front of your webcam. A short body-tracking game powered by MediaPipe Pose. |
| [Background Effects](https://ainofilter.com/camera/background-effects/) | Blur your webcam background, replace it with a colour or a virtual backdrop — person segmentation running locally in your browser. |
| [Face Props](https://ainofilter.com/camera/face-props/) | Try on virtual glasses, hats, mustaches, a beard or a clown nose that follow your face in real time in your webcam — locally in your browser. |
| [Balloon Pop](https://ainofilter.com/camera/balloon-pop/) | Pop rising balloons with your fingertip in front of your webcam. Golden balloons only pop when you pinch them — a hand-tracking game in your browser. |
| [Air Drawing](https://ainofilter.com/camera/air-draw/) | Draw in the air with a pinch and cast spells: a circle makes a shield, a triangle fire, a zigzag lightning. Hand tracking in your browser. |

### Mini AI Lab

| Tool | Purpose |
| --- | --- |
| [Image Classification](https://ainofilter.com/lab/image-classification/) | Recognise objects and animals in a photo with MobileNet V2, running entirely in your browser. No upload. |
| [Depth Estimation](https://ainofilter.com/lab/depth-estimation/) | Turn any photo into a depth map with Depth Anything V2 Small, locally in your browser. Download the result as PNG. |
| [Language Detection](https://ainofilter.com/lab/language-detection/) | Detect the language of any text among 176 languages with fastText lid.176 — instant and private, in your browser. |
| [Sentence Similarity](https://ainofilter.com/lab/sentence-similarity/) | Compare how close two sentences are in meaning with the MiniLM-L6-v2 embedding model, running locally. |
| [Voice Activity Detection](https://ainofilter.com/lab/voice-activity-detection/) | Find where speech starts and stops in an audio file or recording with Silero VAD, in your browser. Play each segment. |
| [Sound Classification](https://ainofilter.com/lab/sound-classification/) | Identify sounds — speech, music, alarms, animals and more — in an audio clip with YAMNet, locally in your browser. |
| [Content Classification](https://ainofilter.com/lab/content-classification/) | Score an image for neutral, drawing, sexy, porn or hentai content with NSFWJS, privately in your browser. Often wrong — use as a hint. |
| [Speech Recognition](https://ainofilter.com/lab/speech-recognition/) | Transcribe audio locally with OpenAI Whisper (tiny, base or small) in your browser. No upload, no account. |
| [Face Blur](https://ainofilter.com/lab/face-blur/) | Automatically blur or pixelate faces in a photo for privacy — detection runs in your browser, nothing is uploaded. |

## Access and data processing

The source implements a free, account-free client application. This records the model described in the checkout, not a verified live commercial offer.

Inference runs in the browser in the reviewed implementation. Model and runtime files are downloaded on demand from model/CDN hosts; local inference does not mean zero network requests. Persona conversations use browser IndexedDB. Camera and microphone access requires permission. Browser storage can be cleared or evicted.

## Limitations

- AI Personas requires WebGPU; some speech models also require it. Capability checks can block incompatible devices.
- Model downloads can be large, particularly for character chat; available memory and device speed affect operation.
- The dedicated Speech to Text studio is English-only. The separate Lab speech-recognition experiment uses multilingual checkpoints.
- Depth estimates are relative, not physical measurements. Sentence similarity does not establish truth.
- Automatic face detection can miss small faces. The content classifier can produce false positives. Inspect output manually.
- Model and voice licenses differ. The studio directory does not grant rights to the underlying model weights.

## Official references

- [Home](https://ainofilter.com/)
- [Model reference](https://ainofilter.com/models/)
- [About](https://ainofilter.com/about/)
- [Privacy](https://ainofilter.com/privacy/)

## Review evidence

- Repository `ainofilter`, revision `7f49794a3969c50cf467d800cfd68bb7e43b8fc2`: `src/seo/routes.ts`, `src/seo/info.ts`, `src/tts/engines.ts`, `src/stt/index.ts`, `src/personas/db.ts`, `src/core/caps.ts`, `src/camera/vision.ts`, `src/lab/tf-demos.ts`, `src/lab/other-demos.ts`, `docs/test-results.md`.

Route definitions and implementation were reviewed together. The README overview omits the dedicated transcription area, so it was not used as the sole inventory. Voice/model claims can differ between older prose and current definitions; this directory avoids promising a fixed total of languages or models.
