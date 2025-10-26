from dataclasses import dataclass


@dataclass
class Config:
    # Конфиг для виспера
    model = 'models/faster-whisper-medium'
    device = 'cuda'
    language='ru'
    compute_type='int8'