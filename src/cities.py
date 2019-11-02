import pandas
from sklearn.cluster import KMeans


def load_cities(path):
    frame = pandas.read_csv(path)
    frame["population_m"] = frame["population"] / 1000000.0
    return frame


def cluster_cities(frame, k, seed):
    columns = ["latitude", "longitude"]
    model = KMeans(n_clusters=k, random_state=seed, n_init=10)
    return model.fit_predict(frame[columns].values)
