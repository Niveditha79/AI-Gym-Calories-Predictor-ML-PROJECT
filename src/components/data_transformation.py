import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
import joblib
import os

class DataTransformation:

    def initiate_data_transformation(self,train_path,test_path):

        train = pd.read_csv(train_path)
        test = pd.read_csv(test_path)

        X_train = train.drop("Calories",axis=1)
        y_train = train["Calories"]

        X_test = test.drop("Calories",axis=1)
        y_test = test["Calories"]

        # numeric columns
        num_features = ["Age","Height","Weight","Duration","Heart_Rate","Body_Temp"]

        # categorical column
        cat_features = ["Gender"]

        numeric_transformer = StandardScaler()
        categorical_transformer = OneHotEncoder()

        preprocessor = ColumnTransformer(
            [
                ("num",numeric_transformer,num_features),
                ("cat",categorical_transformer,cat_features)
            ]
        )

        X_train = preprocessor.fit_transform(X_train)
        X_test = preprocessor.transform(X_test)

        os.makedirs("artifacts",exist_ok=True)

        joblib.dump(preprocessor,"artifacts/preprocessor.pkl")

        return X_train,X_test,y_train,y_test