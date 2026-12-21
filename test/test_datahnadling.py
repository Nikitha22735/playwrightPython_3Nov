import csv
import json
import os

from dotenv import load_dotenv
from openpyxl import load_workbook
import pytest



def test_json():
    with open("data\\creds.json") as data:
        finalOutput = json.load(data)
        # print(finalOutput)
        print(finalOutput["negitiveCreds"]["username"])


def test_csvhandling():
    with open("data\\credentails.csv") as data:
        finalOutput = csv.DictReader(data)
        print(finalOutput)
        l1 = []
        for i in finalOutput:
            l1.append(i)

        print(l1)
        print(l1[2]['username'])


# @pytest.mark.dh
def test_excel():
    workbook = load_workbook("data\\sample_creds.xlsx")
    sheetData = workbook["Sheet2"]
    l1 = []
    for row in sheetData.iter_rows(min_row=2,values_only=True):
        l1.append(row)

    print(l1)


def test_excel_write():
    workbook = load_workbook("data\\sample_creds.xlsx")
    sheetData = workbook["Sheet2"]
    # sheetData.delete_rows(5, sheetData.max_row)
    # sheetData.append(["tst12","value12"])

    # l1 = [[1,1],[2,2],[3,3]]
    # for i in l1:
    #     sheetData.append(i)
    sheetData["A10"]="=SUM(A6:A9)"
    workbook.save("data\\sample_creds.xlsx")


#set nov3Usernmae=testing123
#$env:nov3Password="tripuraPW"
# @pytest.mark.dh
def test_CLI():
    username = os.getenv("nov3Usernmae")
    password = os.getenv("nov3Password")
    print(username)
    print(password)


#pip install python-dotenv
@pytest.mark.dh
def test_env():
    load_dotenv(os.getenv("fileEnvpath"))
    print(os.getenv("nov3Usernmae_env"))
    print(os.getenv("nov3Password_env"))
    print(os.getenv("nov3url_env"))
    # print(username)
    # print(password)






