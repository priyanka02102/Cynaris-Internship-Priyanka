
# Titanic feature engineering function

def create_features(data):

    data = data.copy()

    # Validate family counts

    if data[['SibSp', 'Parch']].isnull().any().any():

        raise ValueError("Family counts cannot be missing")

    # Create FamilySize

    data['FamilySize'] = (
        data['SibSp'] + data['Parch'] + 1
    )

    # Create IsAlone

    data['IsAlone'] = 0

    data.loc[
        data['FamilySize'] == 1,
        'IsAlone'
    ] = 1

    # Select required features

    selected_columns = [
        'Age',
        'Fare',
        'FamilySize',
        'Pclass',
        'Sex',
        'Embarked',
        'IsAlone'
    ]

    return data[selected_columns]
