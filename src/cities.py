import pandas


def load_cities(path):
    frame = pandas.read_csv(path)
    frame["population_m"] = frame["population"] / 1000000.0
    return frame
