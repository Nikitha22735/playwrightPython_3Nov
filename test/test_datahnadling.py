import csv
import json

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


@pytest.mark.dh
def test_excel():
    workbook = load_workbook("data\\sample_creds.xlsx")
    sheetData = workbook["Sheet2"]
    l1 = []
    for row in sheetData.iter_rows(min_row=2,values_only=True):
        l1.append(row)

    print(l1)





