import pandas as pd
from faker import Faker

fake = Faker()
df = pd.DataFrame({"employee": [fake.year() for _ in range(3)]})
print(df)
