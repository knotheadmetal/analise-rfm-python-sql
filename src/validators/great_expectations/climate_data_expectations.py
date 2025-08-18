from great_expectations.dataset import PandasDataset

def validate_climate_data(df: PandasDataset):
    df.expect_column_to_exist("timestamp")
    df.expect_column_to_exist("country")
    df.expect_column_to_exist("avg_temperature")
    df.expect_column_values_to_be_between("avg_temperature", -50, 50)
    df.expect_column_values_to_not_be_null("timestamp")
    df.expect_column_values_to_not_be_null("country")
    df.expect_column_values_to_not_be_null("avg_temperature")
    print("Validação de dados climáticos concluída.")
    return df


