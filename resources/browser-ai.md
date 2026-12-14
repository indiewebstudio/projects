# A practical browser AI trial

A model running on your device can still download runtime and model files from other hosts. Distinguish the download of software from the upload of your inputs, and review the specific tool's implementation or policy before using private material.

## Start with a small, known input

For transcription, use a short recording with words you can check. For speech synthesis, include a name, a number and punctuation you expect to hear. For image analysis, use a picture whose contents you already understand. An interpretable trial is more useful than a long output you cannot inspect.

## Observe the whole workflow

1. Check the browser and GPU requirements before downloading a model.
2. Review the initial download size and where the model comes from.
3. Start inference only after you understand camera or microphone permissions.
4. Inspect the output and any export you actually need: audio, transcript, subtitle timing or image regions.
5. Repeat with an intentionally difficult example, such as a short mixed-language sentence or a small face in a photo.

## What the result does and does not show

A successful run establishes behavior for that input, device, model and browser. It does not establish accuracy on all inputs. Similarity scores do not prove facts, content labels can be wrong, speech models can mishear and face detectors can miss people.

A cached model may load faster on a later visit. Browser storage eviction, private browsing and missing page assets can still prevent offline use. Avoid promising permanent storage or universal offline operation.

## Keep a useful record

Record the model, browser, input type, export format and observed problem. Use synthetic or public inputs when filing feedback. Do not publish private recordings or conversations to demonstrate an error.

[AI No Filter guide](../projects/ainofilter/README.md) explains how these distinctions apply to one studio product.
