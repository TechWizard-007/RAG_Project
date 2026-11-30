import whisper
import json
import os

audios = os.listdir("TheKnowledgeAudio")

model = whisper.load_model("large-v3-turbo")

for audio in audios:
    number = audio.split("_")[0]
    name = audio.split("_")[1][:-4]
    result = model.transcribe(
        f"TheKnowledgeAudio\\{audio}",
        language="hi",
        task="transcribe",         # Force transcription (don't translate)
        beam_size=5,               # Higher accuracy than default 1
        temperature=0,             # Prevents "looping/hallucination" by keeping it deterministic
        fp16=True,                 # Faster and uses less VRAM (must use on RTX 4060)
        initial_prompt="Osho, meditation, consciousness, truth, philosophy, silence, mind, spiritual discourse."
    )

    # print(result["segments"])
    chunks = []

    for segment in result["segments"]:

        chunks.append({"number":number,"title":name,"start":segment["start"],"end":segment["end"],"text":segment["text"].strip()})
        # print(f"[{start:.2f}s - {end:.2f}s]: {text.strip()}")

    chunks_With_Metadata = {"chunks": chunks,"text":result["text"]}
    # print(chunks_With_Metadata)
    with open(f"jsons/{audio}.json","w",encoding = "utf-8") as f:
        json.dump(chunks_With_Metadata,f,ensure_ascii=False,indent=4)