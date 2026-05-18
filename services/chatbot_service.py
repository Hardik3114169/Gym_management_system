import torch

from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    TextIteratorStreamer
)

from threading import Thread


MODEL_ID = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"


tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID
)

model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16,
    device_map="auto"
)


def chatbot_stream_response(message: str):

    prompt = f"""
<|system|>
You are a professional AI Gym Trainer.

Rules:
- Only answer as assistant
- Never generate User messages
- Never continue conversation
- Give short and clean fitness answers
- Focus on gym, workout, diet, fitness

<|user|>
{message}

<|assistant|>
"""

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    ).to(model.device)


    streamer = TextIteratorStreamer(

        tokenizer,

        skip_prompt=True,

        skip_special_tokens=True
    )


    generation_kwargs = dict(

        **inputs,

        streamer=streamer,

        max_new_tokens=200,

        temperature=0.7,
        repetition_penalty=1.2,
        do_sample=True,
        top_k=50,
        top_p=0.95,
    )


    thread = Thread(

        target=model.generate,

        kwargs=generation_kwargs
    )

    thread.start()


    for text in streamer:

        if "User:" in text:

            break

        if "<|user|>" in text:

            break

        yield text