def create_features(data):

    data = data.copy()

    if data[["SibSp", "Parch"]].isnull().any().any():

        raise ValueError("Family counts cannot be missing")

    data["FamilySize"] = data["SibSp"] + data["Parch"] + 1

    data["IsAlone"] = 0

    data.loc[data["FamilySize"] == 1, "IsAlone"] = 1

    selected_columns = [
        "Age",
        "Fare",
        "FamilySize",
        "Pclass",
        "Sex",
        "Embarked",
        "IsAlone",
    ]

    return data[selected_columns]
