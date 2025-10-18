from django.urls import path

from blog.models import Konsultatsiya, Yutuqlar, Natija, Artifaktlar
from blog.views import BoshListView, TextListView, KonsultatsiyaCreateView, YutuqlarListView, NegakambrijListView, \
    KurslarimizListView, KonsultatsiyaCreateView2, TextListView2, TeacherListView, NatijaListView, ArtifaktlarListView

urlpatterns=[
    path('boshlist/<int:id>/', BoshListView.as_view(), name="bosh_list"),



    path('textlistcreate/<int:id>/', TextListView.as_view(), name="text_create"),
    path('konsultatsiyalistcreate/<int:id>/', KonsultatsiyaCreateView.as_view(), name="konsultatsiya_create"),


    path('yutuqlarlistcreate/<int:id>/', YutuqlarListView.as_view(), name="yutuqlar_create"),


    path('negakambrijlistcreate/<int:id>/', NegakambrijListView.as_view(), name="negakambrij_create"),


    path('kurslarimizlistcreate/<int:id>/', KurslarimizListView.as_view(), name="kurslarimiz_create"),


    path('text2listcreate/<int:id>/', TextListView2.as_view(), name="text2_create"),
    path('konsultatsiya2listcreate/<int:id>/', KonsultatsiyaCreateView2.as_view(), name="konsultatsiya2_create"),

    path('teachers/', TeacherListView.as_view(), name='teacher-list-create'),


    path('natijalistcreate/<int:id>/', NatijaListView.as_view(), name="natija_create"),


    path('artifaktlarlistcreate/<int:id>/', ArtifaktlarListView.as_view(), name="artifaktlar_create"),

]
