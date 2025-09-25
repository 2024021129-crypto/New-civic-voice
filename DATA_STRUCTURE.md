# Data Folder Structure

This file describes the structure of the `data/` folder which contains the datasets used for training the voice classification model.

## Folder Structure

```
data/
├── voice_dataset/
│   ├── garbage/
│   │   ├── audio_1.mp3
│   │   ├── audio_2.mp3
│   │   └── ... (429 audio files total)
│   ├── potholes/
│   │   ├── audio_1.mp3
│   │   ├── audio_2.mp3
│   │   └── ... (420 audio files total)
│   └── streetlight/
│       ├── audio_1.mp3
│       ├── audio_2.mp3
│       └── ... (418 audio files total)
├── enhanced_text_dataset/
│   └── hindi_english_civic_complaints.csv
└── text_dataset/
    └── textdata.csv
```

## Dataset Details

### Voice Dataset
- **Total Files**: 1,267 audio files
- **Format**: MP3
- **Categories**: 3 classes
  - `garbage`: 429 files
  - `potholes`: 420 files  
  - `streetlight`: 418 files

### Text Datasets
- **Enhanced Dataset**: `hindi_english_civic_complaints.csv` - Contains bilingual civic complaint data
- **Text Dataset**: `textdata.csv` - Additional text data for analysis

## Note for Developers

The `data/` folder is excluded from the Git repository due to its large size (audio files). To use this project:

1. **For Training**: You'll need to provide your own audio dataset in the same structure
2. **For Deployment**: The trained model (`voice_model.h5`) is included in the repository
3. **Sample Data**: Consider creating a small sample dataset for testing

## Data Format Requirements

### Audio Files
- **Supported Formats**: MP3, WAV, M4A, OGG, FLAC
- **Recommended**: WAV or FLAC for better quality
- **Organization**: Each class should be in its own folder
- **Naming**: Consistent naming pattern (e.g., `audio_1.mp3`, `audio_2.mp3`)

### Adding Your Own Data

To use your own dataset:

1. Create the folder structure as shown above
2. Place audio files in appropriate class folders
3. Update the `VOICE_DATASET` path in the notebook if needed
4. Retrain the model using the Jupyter notebook

## Privacy and Ethics

When working with voice data:
- Ensure you have proper permissions for all audio files
- Respect privacy and data protection regulations
- Consider anonymization for sensitive content
- Follow ethical AI practices for civic applications