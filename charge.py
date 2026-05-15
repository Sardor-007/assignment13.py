from abc import ABC, abstractmethod

class Visit(ABC):
    def __init__(self, patient):
        self.patient = patient

    @abstractmethod
    def charge(self):
        pass

class Checkup(Visit):
    def charge(self):
        return 80_000

class Surgery(Visit):
    def charge(self):
        return 2_000_000

class Consult(Visit):
    def charge(self):
        return 150_000

class Invoice(ABC):
    @abstractmethod
    def export(self, visits):
        pass

class TextInvoice(Invoice):
    def export(self, visits):
        for v in visits:
            print(f"INVOICE #{v.patient}: {v.charge()} CAD")

class Caller(ABC):
    @abstractmethod
    def call(self, visits):
        pass

class PhoneCaller(Caller):
    def call(self, visits):
        for v in visits:
            print(f"[CALL → {v.patient}] Please pay {v.charge()} CAD")

class BillingSystem:
    def __init__(self):
        self.visits = []

    def add(self, visit: Visit):
        self.visits.append(visit)

    def run(self, invoice: Invoice, caller: Caller):
        invoice.export(self.visits)
        caller.call(self.visits)