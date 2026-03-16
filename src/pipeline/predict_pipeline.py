# import joblib
# import pandas as pd

# class PredictPipeline:

#     def predict(self,features):

#         model=joblib.load("artifacts/model.pkl")
#         preprocessor=joblib.load("artifacts/preprocessor.pkl")

#         data_scaled=preprocessor.transform(features)

#         prediction=model.predict(data_scaled)

#         return prediction





import joblib

class PredictPipeline:

    def predict(self,features,model_name):

        model=joblib.load(f"artifacts/models/{model_name}.pkl")

        preprocessor=joblib.load("artifacts/preprocessor.pkl")

        data_scaled=preprocessor.transform(features)

        prediction=model.predict(data_scaled)

        return prediction