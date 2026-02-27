from etl.extraction.load_csv import load_raw_data
from etl.transformation.filter_marseille_raw import filter_marseille
from etl.transformation.clean_data import clean_data
from etl.transformation.aggregate_arrondissements import aggregate
from etl.loading.export_processed import export_data

def main():

    data = load_raw_data()

    data = filter_marseille(data)

    data = clean_data(data)

    data = aggregate(data)

    export_data(data)


if __name__ == "__main__":
    main()