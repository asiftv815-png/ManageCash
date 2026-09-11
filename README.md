**Django Cash Management project using Django Form**

**Context**

- Context
    - Question
    - Solution
        - Virtual Environment Setup
        - Project & App Setup
        - Create Models
        - Register Models in Admin
        - Database Migrations
        - Superuser Create
        - Create Django Forms
        - Templates Setup
        - User Authentication
        - Dashboard
        - Profile
            - Profile Page
            - Update Profile
        - Cash
            - Show All Added cash
            - Add and Update Cash
            - Delete Added cash
        - Expense

**Question**

- Job : Develop a Personal Cash Management web app
    
    > Develop a Personal Cash Management web app to provide users with a convenient and efficient way to manage their finances. This application helps individuals track their income, expenses, and transactions, allowing them to gain insights into their spending habits, save money, and maintain financial stability.
    > 
- Job Specification information
    - Create a new Django project named `Name_ID_ManageCash`.
    - Create a Django app named `ManageCash`.
    - Define the required models for the portfolio app in the models.py file.
        - `AddCash` (user {`many to one User`}, `source`, `datetime`, `amount`, `description`)
        - `Expense` (`many to one User`), `description`, `amount`, `datetime`
    - Create views for Login (`username`/`email` and `password`) and `Registration` (`username`, `email`, `password`, `confirm password`) pages.
    - Create required Django templates:
        - Profile management view.
        - Cash Management Dashboard.
        - Transaction form (`AddCash`/`Expense`)
    - Define URL Patterns and configure project-level URLs.
    - Implement the required Function and Logic in the view.py file.

**Important**

1. Create a new Django project. (Naming Convention: `Name_ID_ManageCash`)
2. Run migration to create the data tables.
3. Create a superuser. (username: `admin`, password: `1234`)
4. Register your models to the Django admin.

**Solution**

**Virtual Environment Setup**

- Create virtual environment
    
    ```
    py -m venv .venv
    ```
    
- Activate virtual environment
    
    ```
    .venv\Scripts\activate.bat
    ```
    
- Install required packages
    
    ```
    pip install django pillow crispy-bootstrap5
    ```
    

---

⬆️ Go to Context

**Project & App Setup**

- Project
    
    ```
    django-admin startproject Tansen_101_ManageCash
    ```
    
- App
    
    ```
    py manage.py startapp ManageCash
    ```
    
- Add app name in settings.py `INSTALLED_APPS`
    
    ```
    INSTALLED_APPS = [
        ...
        # my apps
        'ManageCash'
    ]
    ```
    

---

⬆️ Go to Context

**Create Models**

- Open models.py and create models
    - User authentication model
        
        ```
        # Create your models here.
        class CustomUserModel(AbstractUser):
        
        def __str__(self):
            return f'{self.username}'
        ```
        
        - We will use this model for registration (`username`, `email`, `password`, `confirm password`)
        - We need to add a variable `AUTH_USER_MODEL` in settings.py
            
            ```
            # auth model (app_name.model_name)
            AUTH_USER_MODEL='ManageCash.CustomUserModel'
            ```
            
    - `AddCashModel` model
        
        ```
        class AddCashModel(models.Model):
        
          # relation field
          user=models.ForeignKey(
            CustomUserModel,
            on_delete=models.CASCADE,
            related_name='user_cash',
            null=True
          )
        
          source=models.CharField(max_length=100,null=True)
          datetime=models.DateTimeField(null=True)
          amount=models.FloatField(null=True)
          description=models.TextField(null=True)
        
          def __str__(self):
            return f'{self.user}'
        ```
        
        - We will use this model for storing user cash data
        - In relationship we made `one-to-many (ForeignKey)` cause one user can have multiple cash data
    - `ExpenseModel` model
        
        ```
        class ExpenseModel(models.Model):
          # relation field
          user=models.ForeignKey(
            CustomUserModel,
            on_delete=models.CASCADE,
            related_name='user_expense',
            null=True,
          )
        
          description=models.TextField(null=True)
          amount=models.FloatField(null=True)
          datetime=models.DateTimeField(null=True)
        
          def __str__(self):
            return f'{self.user}'
        ```
        
        - We will use this model to store user expense data
        - In relationship we made `one-to-many (ForeignKey)` relation cause one user can have multiple expense data

---

⬆️ Go to Context

**Register Models in Admin**

- Register all models in admin.py
    
    ```
    from django.contrib import admin
    from ManageCash.models import *
    
    # Register your models here.
    admin.site.register([
      CustomUserModel,
      AddCashModel,
      ExpenseModel,
    ])
    ```
    

---

⬆️ Go to Context

**Database Migrations**

- Project Level Migrations
    
    ```
    py manage.py makemigrations
    ```
    
    ```
    py manage.py migrate
    ```
    
- App Level Migrations
    
    ```
    py manage.py makemigrations ManageCash
    ```
    
    ```
    py manage.py migrate ManageCash
    ```
    

---

⬆️ Go to Context

**Superuser Create**

- Create superuser
    
    ```
    py manage.py createsuperuser
    ```
    

---

⬆️ Go to Context

**Create Django Forms**

- Create a file forms.py and create django forms in it
    - `RegisterForm`, `LoginForm` and `UserModifyForm`
        
        ```
        from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
        
        # user creation form
        class RegisterForm(UserCreationForm):
            class Meta:
                model = CustomUserModel
                fields = ['username', 'email', 'password1', 'password2']
        
        # authentication form
        class LoginForm(AuthenticationForm):
            pass
        
        # to modify auth user data
        class UserModifyForm(UserChangeForm):
          password=None
          class Meta:
            model=CustomUserModel
            fields=['username','email']
        ```
        
        - Both form is based on our custom user model which we named `CustomUserModel` in models.py
        - Here `password1` and `password2` in register page one is password and another is confirm password
        - We will use `UserModifyForm` to modify auth user data
        - Comment this part in settings.py to skip default validation
            
            ```
            # AUTH_PASSWORD_VALIDATORS = [
            #     {
            #         'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
            #     },
            #     {
            #         'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
            #     },
            #     {
            #         'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
            #     },
            #     {
            #         'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
            #     },
            # ]
            ```
            
    - `AddCashForm`
        
        ```
        class AddCashForm(forms.ModelForm):
          class Meta:
            model=AddCashModel
            fields='__all__'
            exclude=['user']
            widgets={
              'datetime':forms.DateTimeInput(attrs={
                'type':'datetime-local',
              })
            }
        ```
        
        - Widget is used to make the `datetime` field appear properly
        - The excluded one field will be handle in views.py
    - `ExpenseForm`
        
        ```
        class ExpenseForm(forms.ModelForm):
          class Meta:
            model=ExpenseModel
            fields='__all__'
            exclude=['user']
            widgets={
              'datetime':forms.DateTimeInput(attrs={
                'type':'datetime-local'
              })
            }
        ```
        
        - Widget is used to make the `datetime` field appear properly
        - The excluded one field will be handle in views.py

---

⬆️ Go to Context

**Templates Setup**

- Create all the HTML files
    
    ```
    📁 templates
    ├── 📁 master
    │   ├── 🌐 base-form.html
    │   ├── 🌐 base.html
    │   ├── 🌐 messsages.html
    │   └── 🌐 nav.html
    ├── 🌐 cash-list.html
    ├── 🌐 dashboard-page.html
    └── 🌐 expense-list.html
    ```
    
    - We are using single base-form.html for every form we defined in forms.py
- Make sure to use crispy form in the base-form.html

---

⬆️ Go to Context

**User Authentication**

- For registration
    - Create function in views.py
        
        ```
        def register_page(request):
          if request.method=="POST":
            form_data=RegisterForm(request.POST)
            if form_data.is_valid():
              form_data.save()
              messages.success(request,'Success')
              return redirect('login_page')
        
          # to show the empty form
          form_data=RegisterForm()
          context={
            'form_data':form_data,
            'form_title':'Register Form',
            'form_btn':'Register',
          }
          return render(request,'master/base-form.html',context=context)
        ```
        
        - Make sure base-form.html has `csrf torken` and `method="POST" enctype="multipart/form-data"`
    - Add URL pattern in urls.py
- For login
    - Create function in views.py
        
        ```
        def login_page(request):
        
          if request.method=="POST":
            form_data=LoginForm(request,request.POST)
            if form_data.is_valid():
              user=form_data.get_user()
              if user:
                login(request,user)
                messages.success(request,'Success')
                return redirect('dashboard_page')
        
          # to show the empty form
          form_data=LoginForm()
          context={
            'form_data':form_data,
            'form_title':'Login Form',
            'form_btn':'Login',
          }
          return render(request,'master/base-form.html',context=context)
        ```
        
        - In here we used `get_user()` from the form data
    - Add URL pattern in urls.py
- Do the same for `logout_page` function

---

⬆️ Go to Context

**Dashboard**

- Just render it for first time, later we will update (first user need to add cash and expense then we will update this dashboard)
- Update as follows
    
    ```
    @login_required
    def dashboard_page(request):
    
      cash_data=AddCashModel.objects.filter(user=request.user)
      expense_data=ExpenseModel.objects.filter(user=request.user)
    
      total_income=cash_data.aggregate(
        total=Sum('amount')
      )['total'] or 0
      total_expense=expense_data.aggregate(
        total=Sum('amount')
      )['total'] or 0
    
      current_balance=total_income-total_expense
    
      context={
        'total_income':total_income,
        'total_expense':total_expense,
        'current_balance':current_balance,
        'cash_data':cash_data,
        'expense_data':expense_data,
      }
    
      return render(request,'dashboard-page.html',context=context)
    ```
    
    - We used `aggregate` for calculation in the query
    - We can use try except but this time we used `or 0` so when there is no data it won't show error

---

⬆️ Go to Context

**Profile**

**Profile Page**

- Just render this page
- We will access all data using `related_name`

---

⬆️ Go to Context

**Update Profile**

- We can update the current user data using this view
    
    ```
    @login_required
    def profile_update(request):
      current_user=request.user
      if request.method=="POST":
        form_data=UserModifyForm(request.POST,instance=current_user)
        if form_data.is_valid():
          form_data.save()
          messages.success(request,'Success')
          return redirect('dashboard_page')
    
      form_data=UserModifyForm(instance=current_user)
      context={
        'form_data':form_data,
        'form_title':'Profile Update Form',
        'form_btn':'Profile Update',
      }
      return render(request,'master/base-form.html',context=context)
    ```
    
    - In here we used `UserModifyForm` to modify current user data

---

⬆️ Go to Context

**Cash**

**Show All Added cash**

```
@login_required
def cash_list(request):
  cash_data=AddCashModel.objects.filter(user=request.user)

  context={
    'cash_data':cash_data
  }
  return render(request,'cash-list.html',context=context)
```

- Why we're first showing the cash list and not doing the `add cash` first, reason is simple, we need the `add cash` button which we planned to put in the list page

---

⬆️ Go to Context

**Add and Update Cash**

- Both are using same HTML base form
    
    ```
    @login_required
    def add_cash(request):
      if request.method=="POST":
        form_data=AddCashForm(request.POST)
        if form_data.is_valid():
          data=form_data.save(commit=False)
          data.user=request.user
          data.save()
          messages.success(request,'Success')
          return redirect('cash_list')
    
      form_data=AddCashForm()
      context={
        'form_data':form_data,
        'form_title':'Add Cash Form',
        'form_btn':'Add Cash',
      }
      return render(request,'master/base-form.html',context=context)
    
    @login_required
    def update_cash(request,id):
      cash_data=AddCashModel.objects.get(id=id)
      if request.method=="POST":
        form_data=AddCashForm(request.POST,instance=cash_data)
        if form_data.is_valid():
          data=form_data.save(commit=False)
          data.user=request.user
          data.save()
          messages.success(request,'Success')
          return redirect('cash_list')
    
      form_data=AddCashForm(instance=cash_data)
      context={
        'form_data':form_data,
        'form_title':'Update Cash Form',
        'form_btn':'Update Cash',
      }
      return render(request,'master/base-form.html',context=context)
    ```
    

---

⬆️ Go to Context

**Delete Added cash**

```
@login_required
def delete_cash(request,id):
  cash_data=AddCashModel.objects.get(id=id)
  cash_data.delete()
  return redirect('cash_list')
```

---

⬆️ Go to Context

**Expense**

- We need to do the exact same as cash for expense also
    - Add
    - Update
    - Delete

---

⬆️ Go to Context
