import pandas as pd 
from datetime import datetime
import csv
from data_entry import get_date,get_amount,get_category,get_description

class CSV:
    CSV_FILE="finance.csv"
    COLUMNS=['date','amount','category','description']
    FORMAT='%d-%m-%Y'
    
    # for creating the csv file or if exist then read 
    @classmethod
    def initialize_file(cls):
        # try to read if file is there
        try :
            pd.read_csv(cls.CSV_FILE)
        # if file not found
        except FileNotFoundError:
            # create a file .. dataframe ka use its a table which is stored in memory
            df = pd.DataFrame(columns=cls.COLUMNS)
            # now save the columns in csv file 
            df.to_csv(cls.CSV_FILE,index=False) 
        # add entries in file 
    @classmethod
    def add_entry(cls,date,amount,category,description):
            new_entry={
               'date' : date,
               'amount': amount,
               'category': category,
               'description': description 
            }
            with open(cls.CSV_FILE,"a",newline="") as file:
                writer = csv.DictWriter(file,fieldnames=cls.COLUMNS)
                writer.writerow(new_entry)
    print('added successfully...')
        # ======================================================  
    @classmethod
    def get_transaction(cls,start_date,end_date):
         df = pd.read_csv(cls.CSV_FILE)
         df['date']=pd.to_datetime(df['date'], format=cls.FORMAT)
         start_date= datetime.strptime(start_date,cls.FORMAT)
         end_date= datetime.strptime(end_date,cls.FORMAT)

         mask = (df['date'] >= start_date) & (df['date'] <=end_date)
         filtered_df= df.loc[mask]
         if filtered_df.empty:
              print(' no transcation found in the given date ')
         else:
            print(f"transcation from {start_date.strftime(cls.FORMAT)} to {end_date.strftime(cls.FORMAT)}")
            print(filtered_df.to_string(index=False, formatters= {'date' : lambda x:x.strftime(cls.FORMAT)}))  
            total_income = filtered_df[filtered_df['category']=='Income'] ['amount'].sum()
            total_expense = filtered_df[filtered_df['category']=='Income'] ['amount'].sum()
            print(f'total income: ${total_income:.2f}')
            print(f'total expense: ${total_expense:.2f}')
            print(f'net saving: ${total_income-total_expense:.2F}')
         return filtered_df  

        
def add():
    CSV.initialize_file()
    date= get_date('enter the date or enter for current date: ',allow_default=True)
    amt= get_amount()
    category=get_category()
    des= get_description()
    CSV.add_entry(date, amt, category,des)

def main():
     while True:
          print('\n1.add the entry:')
          print('2. view transcation')
          print('3.exit')

          user= input('enter the choice : ')

          if user == '1':
               add()
          elif user =='2':
               start_date=get_date('entet the start date:')
               end_date=get_date('entet the end date:')
               print('------------------------------------------------------------------------------------------')
               df= CSV.get_transaction(start_date,end_date)
               print('------------------------------------------------------------------------------------------')
          elif user=='3':
               print('exiting..')
               break
          else:
               print('evalid entry')
if __name__ == '__main__':
     main()
