from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

sample_signs = [
    '你好',
    '谢谢',
    '我需要帮助',
    '请稍等',
    '很高兴见到你'
]

@app.get('/predict')
def predict():
    return {
        'translation': random.choice(sample_signs),
        'confidence': '98.6%'
    }
