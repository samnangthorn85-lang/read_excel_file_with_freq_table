from openpyxl import load_workbook
import pandas as pd
import math 
import numpy as np
import statistics 
import pathlib

def excel_to_df(path, sheet=None):
    wb = load_workbook(path,read_only= True , data_only= True)
    ws = wb[sheet] if sheet else wb.active
    rows = ws.iter_rows(values_only = True )
    header = next(rows)
    data=[]
    for row in rows:
        if all(cell is None for cell in row ):
            continue
        data.append(row)
    wb.close()    

    return pd.DataFrame(data,columns=header) 


def frequency(df):
    print("column:",list(df.columns))
    col= input("Enter the column :")
  
    if col not in  df.columns :
        print(f"There are as such as {col} ")
        return None
    df = df.dropna(subset=[col])  
    freq = df[col].value_counts().sort_index()
    total =  freq.sum()
    table =pd.DataFrame({col:freq.index,"freq":freq.values})
    table["freq%"]=(table["freq"]/total*100).round()
    table["freq_up"]=table["freq"].cumsum()
    table["freq%_up"]=table["freq%"].cumsum()
    table["freq_down"]=table["freq"][::-1].cumsum()[::-1]
    table["freq%_down"]=table["freq%"][::-1].cumsum()[::-1]

    return table 

def frequency_bin(df):
    k=0
    j=0
    
    print("column",list(df.columns))
    col = input("Enter the column:")
    
    if col not in df.columns:
        print(f"There are as such as {col} ")
        return None 
    df = df.dropna(subset=[col])  
    
    n = len(df[col])

    #let k = 2*K
    while j<n:
        k=k+1
        j=2**k

    high = df[col].iloc[0]
    for i in range(len(df[col])):
        if high < df[col].iloc[i]:
            high = df[col].iloc[i]
          

    low = df[col].iloc[0]
    for i in range(len(df[col])):
        if low >  df[col].iloc[i] :
            low = df[col].iloc[i]
  
    width = math.ceil((high-low)/k)
    egdes = [low+width*m for m in range(k+1)]     

    freq = pd.cut(df[col],bins= egdes,right=True,include_lowest=True).value_counts().sort_index()
    total = freq.sum()
    table = pd.DataFrame({col:freq.index,"freq":freq.values}).round()
    table["freq%"]=(table["freq"]/total*100).round()
    table["freq_up"]=table["freq"].cumsum()
    table["freq%_up"]=  table["freq%"].cumsum()
    table["freq_down"]=table["freq"][::-1].cumsum()[::-1]
    table["freq%_down"]=  table["freq%"][::-1].cumsum()[::-1]

    return table



def mid_point(df):
      print("mean:", statistics.mean(df))           # average
      print("median:", statistics.median(df))       # middle value
      print("mode:", statistics.multimode(df))      # list of ALL modes (like df.mode)

def freq_letter(df):
    print("columns:",list(df.columns))
    col=input("Enter the columns:")
   
    if col not in df.columns:
        print("wrong columns.")
        return None
    df = df.dropna(subset=[col])
    # freq = df[col].str.split().explode()
    freq = df[col].value_counts().sort_index()
    # freq = df.groupby(col).size()
    freq = freq.astype(float)
    total = freq.sum()
    table = pd.DataFrame({col:freq.index,"freq":freq.values}).round()
    table["freq%"]=(table["freq"]/total*100).round()
    table["freq_up"]= table["freq"].cumsum()
    table["freq%_up"]= table["freq%"].cumsum()
    table["freq_down"]= table["freq"][::-1].cumsum()[::-1]
    table["freq%_down"]= table["freq%"][::-1].cumsum()[::-1]
    
    return table 
        

def main ():
   while True : 
    try:
       
      path = input("Please input file path:").strip('"\'')
      
      sheet = input("Enter sheet:")
    
      data = excel_to_df(path,sheet)
      while True:
        try:
           choice = input("Enter type of variable C for class  N for not class and L for letter :").strip().lower()
           if choice=="n":
            data= frequency(data)
            print(data)
            mid_point (data["freq"])
            return
           

           elif choice =="c":
             data = frequency_bin(data)
             print(data)
             mid_point (data["freq"])
             return

           elif choice=="l":
              data= freq_letter(data)
              print(data)
              mid_point (data["freq"])
              return
          

           else:
             print("wrong input. ")   
        except KeyError     :
             print(f"Wrong key word.")  
        except ValueError   :
             print(f"Wrong key word.")


      

    except FileNotFoundError:
         print("Not found :")   
      
    except ValueError as e :
          
          print (f"error:{e}")   

    except KeyError :
        print("error")

    except Exception as e :  
        print(type(e),"->",e)   


 

if __name__=="__main__":
     main()  



    



