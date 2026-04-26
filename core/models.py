from django.db import models

# class Document(models.Model):
#     PP = 'PP'
#     IDCARD = 'ID'
#     OT = 'OT'
#     DOC_TYPES = (
#         (PP, 'Passport'),
#         (IDCARD, 'Identity Card'),
#         (OT, 'Others')
#     )
#     dtype = models.CharField(choices=DOC_TYPES, max_length=2)
#     doc_number = models.CharField(max_length=50)

#     def __str__(self) -> str:
#         return self.doc_number

class Customer(models.Model):
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    department = models.CharField(max_length=50, default='Developer')
    # document = models.ManyToManyField(Document)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name
