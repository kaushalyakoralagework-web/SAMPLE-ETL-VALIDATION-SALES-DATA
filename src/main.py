from .load_data import loading_sales_data
import os 
from .validation import run_all_validations


file_path = os.path.join(os.path.dirname(__file__),"../data/Superstore.csv")

def run_validations():
    df=loading_sales_data(file_path)
    validate_data=run_all_validations(df)

    for result in validate_data:
        print(result)



if __name__=="__main__":
    run_validations()

 



