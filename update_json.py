import json
import os

images = [
    'WhatsApp Image 2026-07-04 at 23.38.01.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.02.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.04.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.07.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.09.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.097.jpeg',
    'WhatsApp Image 2026-07-04 at 23.38.10.jpeg',
    'WhatsApp Image 2026-07-04 at 23.39.55.jpeg',
    'WhatsApp Image 2026-07-04 at 23.39.5589.jpeg',
    'WhatsApp Image 2026-07-04 at 23.39.56.jpeg'
]

translations = {
    'en': {'title': 'Premium Seafood', 'description': 'Export quality fresh catch.'},
    'id': {'title': 'Seafood Premium', 'description': 'Tangkapan segar kualitas ekspor.'},
    'ja': {'title': 'プレミアムシーフード', 'description': '輸出品質の新鮮な魚介類。'},
    'zh': {'title': '优质海鲜', 'description': '出口级新鲜渔获。'}
}

for lang, text in translations.items():
    file_path = f'src/messages/{lang}.json'
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for i in range(10):
        data['gallery']['images'][f'new_img_{i+1}'] = text
        
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

print('JSON files updated.')
