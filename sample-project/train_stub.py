"""Synthetic training stub with intentional reproducibility defects for kit verification."""

DATA_ROOT = "/home/researcher/private_datasets/bearing_v2"


class DummyScaler:
    def fit_transform(self, x):
        return x


def train_test_split(x, ratio=0.8):
    cut = int(len(x) * ratio)
    return x[:cut], x[cut:]


def run_experiment():
    raw_data = [1.0, 2.0, 3.0, 4.0, 5.0]
    # Intentional defect: scaler fitted BEFORE train_test_split (data leakage)
    scaled = DummyScaler().fit_transform(raw_data)
    train_x, test_x = train_test_split(scaled)
    return len(train_x), len(test_x)


if __name__ == "__main__":
    print("Stub split:", run_experiment(), "from", DATA_ROOT)
