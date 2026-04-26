from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Customer
from .serializers import CustomerSerializer

context = dict()

# ViewSet will generate automatically Create, Read, Update, and Delete API endpoints.
# class CustomerViewSet(viewsets.ModelViewSet):
#     queryset = Customer.objects.all()
#     print(queryset)
#     serializer_class = CustomerSerializer

# class DepartmentViewSet(viewsets.ModelViewSet):
#     queryset = Customer.objects.filter(department='blockchain')
#     serializer_class = CustomerSerializer

# def customer_list(request):
#     cust_objects = Customer.objects.all()
#     # taking user input
#     cust_name = request.GET.get('cust_name')

#     if cust_name != '' and cust_name is not None:
#         cust_objects = cust_objects.filter(name__icontains = cust_name)

#     return render(request, 'core/cust_list.html', {'cust_objects':cust_objects})

# def home(request):
#     print(type(context))
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         address = request.POST.get('address')
#         department = request.POST.get('department')
#         # return HttpResponse(f"Age: {age} Name: {fname} {lname}")
#         if name and address and department:
#             context['name'] = name
#             context['address'] = address
#             context['department'] = department
#             context['message'] = f"Age: {name} Name: {address} {department}"

#             # Save the input to the UserProfile model
#             customer_created = Customer(name=name, address=address, department=department)
#             customer_created.save()

#             context['message'] = f"Customer created"
#         else:
#             context['message'] = "Empty value not allowed"
#     return render(request, "core/register.html", context)

# @api_view decorator is used to turn a regular Django view function into a RESTful API endpoint 
@api_view(['POST'])
def register_customer(request):
    name = request.data.get('name')
    address = request.data.get('address')
    department = request.data.get('department')
    
    # Perform validation or any other logic you need
    if not all([name, address, department]):
        return Response({"error": "All fields are required."}, status=status.HTTP_400_BAD_REQUEST)
    else:
        # Save the input to the UserProfile model
        customer_created = Customer(name=name, address=address, department=department)
        customer_created.save()
    
    # Example response data
    response_data = {
        "message": "Customer registered successfully!",
        "customer": {
            "name": name,
            "department": department
        }
    }
    
    return Response(response_data, status=status.HTTP_201_CREATED)

@api_view(['GET'])
def list_api(request):
    if request.method == 'GET':
        customers = Customer.objects.all()
        serializer = CustomerSerializer(customers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
# @api_view(['PATCH'])
# def update_patch_api(request, pk):
#     try:
#         # Fetch the customer instance based on the primary key (id)
#         customer = Customer.objects.get(pk=pk)
#     except Customer.DoesNotExist:
#         return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)

#     # Use partial=True to allow partial updates (only updating the 'name' field)
#     serializer = CustomerSerializer(customer, data=request.data, partial=True)

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     else:
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# @api_view(['PUT'])
# def update_put_api(request):
#     pk = request.data.get('id')
#     if not pk:
#         return Response({'error': 'ID not provided'}, status=status.HTTP_400_BAD_REQUEST)

#     try:
#         customer = Customer.objects.get(pk=pk)
#     except Customer.DoesNotExist:
#         return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)

#     # Deserialize the incoming data
#     serializer = CustomerSerializer(customer, data=request.data)

#     if serializer.is_valid():
#         serializer.save()
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     else:
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# @api_view(['DELETE'])
# def delete_api(request):
    pk = request.data.get('id')

    if not pk:
        return Response({'error': 'ID not provided'}, status=status.HTTP_400_BAD_REQUEST)

    try:
        customer = Customer.objects.get(pk=pk)
        customer.delete()
        return Response({'message': 'Customer deleted successfully'}, status=status.HTTP_204_NO_CONTENT)
    except Customer.DoesNotExist:
        return Response({'error': 'Customer not found'}, status=status.HTTP_404_NOT_FOUND)