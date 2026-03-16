from src.components.data_ingestion import DataIngestion
from src.components.data_transformation import DataTransformation
from src.components.model_trainer import ModelTrainer
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
class TrainPipeline:

    def run_pipeline(self):

        ingestion=DataIngestion()
        train,test=ingestion.initiate_data_ingestion()

        transform=DataTransformation()
        X_train,X_test,y_train,y_test=transform.initiate_data_transformation(train,test)

        trainer=ModelTrainer()
        trainer.initiate_model_training(X_train,X_test,y_train,y_test)
if __name__ == "__main__":
    obj = TrainPipeline()
    obj.run_pipeline()