from django.shortcuts import render
from rest_framework import status, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import RegisterSerializer,SendEmailSerializer,VerifyOTPEmailCodeSerializer
from .models import User,EmailOTP
from dotenv import  load_dotenv


import os
import random
import smtplib
import  datetime

load_dotenv()

website_code = os.getenv('SMTP_WEBSITE_CODE')


class RegisterAPI(APIView):
    serializer_class = RegisterSerializer

    def post(self,request):

        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            username = serializer.validated_data['username']
            fullname = serializer.validated_data['fullname']
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']

            user = User.objects.create(username=username,full_name=fullname,email=email,password=password)
            user.save()
            print(serializer.data)

            return Response({'message':f'{username} muvaffaqiyatli ro`yxatdan o`tdi'},status=201)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)




class CreateRandomMath(APIView):
    def get(self,request):
        son1 = random.randint(1,10)
        son2 = random.randint(1,10)

        return Response({"son1": son1, "son2": son2})



class SendVerificationCodeEmail(APIView):
    serializer_class = SendEmailSerializer
    def post(self,request):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']
            son1 = serializer.validated_data['son1']
            son2 = serializer.validated_data['son2']
            natija = serializer.validated_data['natija']


            if son1 + son2 != natija:
                return  Response({"error": "Berilgan javob xato!!!"}, status=status.HTTP_400_BAD_REQUEST)


            otp = random.randint(1000,9999)
            try:
                with smtplib.SMTP('smtp.gmail.com', 587) as server:
                    server.starttls()
                    server.login('axmedovasadbek209@gmail.com', website_code)
                    server.sendmail("axmedovasadbek209@gmail.com", email,f'Your verification code {otp}')

                    EmailOTP.objects.filter(email=email).delete()

                    EmailOTP.objects.create(email=email, otp=otp)

                    print(f'{email} ga {otp} kod yuborildi')
                    return Response({"detail":"Tasdiqlash kodi muvaffaqiyatli yuborildi."}, status=status.HTTP_200_OK)

            except Exception as e:
                return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return  Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class VerifyEmailOTP(APIView):
    serializer_class = VerifyOTPEmailCodeSerializer
    def post(self,request):

        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            otp = serializer.validated_data['otp']
            data = EmailOTP.objects.filter(email=email, otp=otp).first()

            if data:
                current_time = datetime.datetime.now(datetime.timezone.utc)

                if current_time - data.created_at >= datetime.timedelta(minutes=5):
                    data.delete()

                    return Response({
                        "error": "Berilgan VERIFICATION OTP kodga 5 minutdan o'tdi va bu \n muddati tugagan hisoblanadi!"
                    }, status=status.HTTP_400_BAD_REQUEST)

                data.delete()

                return Response({"message": "New OTP accepted"})
            return Response({"message":"OTP noto'g'ri"}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)






def home(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()

        if user is not None:
            return render(request, 'result.html', {'user': user})
        else:
            return render(request, 'index.html', {
                'error': 'User not found'
            })
    return render(request, 'index.html')


