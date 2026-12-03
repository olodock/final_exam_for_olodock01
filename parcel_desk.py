"""STUDENT-DESIGNED CLASS: Campus Parcel Pickup Desk.

Design and implement the class ParcelDesk completely on your own.
No class, attribute or method skeleton is supplied in this file.

Required public interface (see exam handout and test_system.py):

    ParcelDesk()
    register(tracking_id: str, owner: str) -> Parcel
    find(tracking_id: str) -> Parcel
    pending_for(owner: str) -> list[str]
    pickup(tracking_id: str, owner: str) -> str
    history() -> list[str]
    __len__() -> int

Receipts are strings such as "Receipt #1: PK-10 (Mali)".
No PickupRecord class exists in this revised two-class exam.

You may import Parcel from parcel.py and choose your own private data
structures, validation, and helper methods.  Do not edit test_system.py.
"""

# Write the entire ParcelDesk class below.
from parcel import Parcel

class ParcelDesk():
    def __init__(self):
        self.parcels = []
        self.r_num = 0
        self.reciepts = []

    def register(self, tracking_id, owner):
        p = Parcel(tracking_id, owner)
        self.parcels.append(p)
        return p
    def find(self, tracking_id):
        for p in self.parcels:
            if p.tracking_id == tracking_id:
                return p

    def pending_for(self,owner):
        temp = []
        for p in self.parcels:
            if p.owner == owner and p.collected == False:
                temp.append(p)
        return temp

    def pickup(self, tracking_id, owner):
        for p in self.parcels:
            if p.owner == owner and p.collected == False and p.tracking_id == tracking_id:
                p.mark_collected()
                self.r_num += 1
                self.reciepts.append(f'Reciept #{self.r-self.r_num} {p.tracking_id} ({p.owner})')
        return f'Reciept #{self.r_num} {p.tracking_id} ({p.owner})'

    @property
    def history(self):
        string = ""
        for r in self.reciepts:
            string += f'{r}\n'
        return string
        
    def __len__(self):
        return len(self.parcels)            
