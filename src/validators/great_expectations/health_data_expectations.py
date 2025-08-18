from great_expectations.dataset import PandasDataset

def validate_health_data(df: PandasDataset):
    df.expect_column_to_exist("date")
    df.expect_column_to_exist("region")
    df.expect_column_to_exist("respiratory_diseases")
    df.expect_column_values_to_be_between("respiratory_diseases", 0, 10000)
    df.expect_column_values_to_not_be_null("date")
    df.expect_column_values_to_not_be_null("region")
    print("Validação de dados de saúde concluída.")
    return df


