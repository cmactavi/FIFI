import csv
from datetime import datetime

def displaySorted():
    invlist = []
    with open("inventory.csv", "r") as inventory:
        reader = csv.DictReader(inventory)
        for row in reader:
            invlist.append(row)

    toSort = invlist
    displaylist = sortExpiry(toSort)
    return displaylist


def sortExpiry(toSort):
    # Convert yyyy/mm/dd string into datetime object
    sortDict = sorted(
        toSort,
        key=lambda item: datetime.strptime(item["expiry date"], "%Y/%m/%d")
    )
    return sortDict