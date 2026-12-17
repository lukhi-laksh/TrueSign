from src.pipeline.training import TrainingPipeline
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    tracking_pipeline = TrainingPipeline()
    tracking_pipeline.run_pipeline()