def extract_datasets(text, topic):
    topic = topic.lower()

    dataset_map = {
        "health": ["MIMIC-III", "ChestX-ray14", "MedNIST"],
        "climate": ["NOAA Climate Data", "ERA5 Dataset", "NASA GISS"],
        "agriculture": ["PlantVillage Dataset", "CropDeep", "AgriFieldNet"],
        "nlp": ["GLUE Benchmark", "SQuAD Dataset", "Common Crawl"],
        "vision": ["ImageNet", "COCO Dataset", "Open Images"],
        "bias": ["FairFace Dataset", "CelebA", "UTKFace Dataset"]
    }

    for key in dataset_map:
        if key in topic:
            return dataset_map[key]

    return [f"{topic.title()} Research Dataset", "Open Research Corpus"]
