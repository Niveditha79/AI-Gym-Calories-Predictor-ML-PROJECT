# # # # from sklearn.ensemble import RandomForestRegressor
# # # # import joblib

# # # # class ModelTrainer:

# # # #     def initiate_model_training(self,X_train,X_test,y_train,y_test):

# # # #         model=RandomForestRegressor()

# # # #         model.fit(X_train,y_train)

# # # #         joblib.dump(model,"artifacts/model.pkl")

# # # #         return model


# # # from sklearn.ensemble import RandomForestRegressor
# # # from sklearn.metrics import r2_score, mean_absolute_error
# # # import joblib
# # # import mlflow
# # # import mlflow.sklearn
# # # import os

# # # class ModelTrainer:

# # #     def initiate_model_training(self,X_train,X_test,y_train,y_test):

# # #         mlflow.set_experiment("Calories_Prediction_Project")

# # #         with mlflow.start_run():

# # #             model = RandomForestRegressor()

# # #             model.fit(X_train,y_train)

# # #             y_pred = model.predict(X_test)

# # #             r2 = r2_score(y_test,y_pred)
# # #             mae = mean_absolute_error(y_test,y_pred)

# # #             # log parameters
# # #             mlflow.log_param("model","RandomForest")

# # #             # log metrics
# # #             mlflow.log_metric("r2_score",r2)
# # #             mlflow.log_metric("mae",mae)

# # #             # log model
# # #             mlflow.sklearn.log_model(model,"model")

# # #             os.makedirs("artifacts",exist_ok=True)

# # #             joblib.dump(model,"artifacts/model.pkl")

# # #         return model



# # from sklearn.ensemble import RandomForestRegressor
# # from sklearn.metrics import r2_score, mean_absolute_error
# # import joblib
# # import mlflow
# # import mlflow.sklearn

# # class ModelTrainer:

# #     def initiate_model_training(self,X_train,X_test,y_train,y_test):

# #         mlflow.set_experiment("Calories_Prediction_Project")

# #         with mlflow.start_run():

# #             model = RandomForestRegressor()

# #             model.fit(X_train,y_train)

# #             y_pred = model.predict(X_test)

# #             r2 = r2_score(y_test,y_pred)
# #             mae = mean_absolute_error(y_test,y_pred)

# #             # log parameters
# #             mlflow.log_param("model","RandomForest")

# #             # log metrics
# #             mlflow.log_metric("r2_score",r2)
# #             mlflow.log_metric("mae",mae)

# #             # log model
# #             mlflow.sklearn.log_model(model,"model")

# #             joblib.dump(model,"artifacts/model.pkl")

# #         return model



# from sklearn.ensemble import RandomForestRegressor
# from sklearn.metrics import r2_score
# from xgboost import XGBRegressor
# from catboost import CatBoostRegressor
# import joblib
# import mlflow
# import mlflow.sklearn
# import os

# class ModelTrainer:

#     def initiate_model_training(self,X_train,X_test,y_train,y_test):

#         models = {
#             "random_forest": RandomForestRegressor(),
#             "xgboost": XGBRegressor(),
#             "catboost": CatBoostRegressor(verbose=0)
#         }

#         os.makedirs("artifacts/models", exist_ok=True)

#         for name, model in models.items():

#             mlflow.set_experiment("Calories_Prediction_Project")

#             with mlflow.start_run(run_name=name):

#                 model.fit(X_train,y_train)

#                 y_pred = model.predict(X_test)

#                 r2 = r2_score(y_test,y_pred)

#                 mlflow.log_param("model",name)
#                 mlflow.log_metric("r2_score",r2)

#                 mlflow.sklearn.log_model(model,name)

#                 joblib.dump(model,f"artifacts/models/{name}.pkl")







from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor
from xgboost import XGBRegressor
from catboost import CatBoostRegressor
from sklearn.metrics import r2_score
import joblib
import mlflow
import mlflow.sklearn
import os


class ModelTrainer:

    def initiate_model_training(self,X_train,X_test,y_train,y_test):

        models = {

            "linear_regression": LinearRegression(),

            "decision_tree": DecisionTreeRegressor(),

            "random_forest": RandomForestRegressor(),

            "gradient_boosting": GradientBoostingRegressor(),

            "knn": KNeighborsRegressor(),

            "xgboost": XGBRegressor(),

            "catboost": CatBoostRegressor(verbose=0)
        }

        os.makedirs("artifacts/models",exist_ok=True)

        for name,model in models.items():

            mlflow.set_experiment("Calories_Prediction_Project")

            with mlflow.start_run(run_name=name):

                model.fit(X_train,y_train)

                y_pred = model.predict(X_test)

                r2 = r2_score(y_test,y_pred)

                mlflow.log_param("model",name)

                mlflow.log_metric("r2_score",r2)

                mlflow.sklearn.log_model(model,name)

                joblib.dump(model,f"artifacts/models/{name}.pkl")
