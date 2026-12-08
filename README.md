# مكتبة awsgi2 للغة APL

مكتبة awsgi2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `awsgi2`.

## التثبيت

```
عمار مكتبة تحميل awsgi2
```

أو من داخل مشروعك:

```apl
استورد awsgi2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `awsgi2`، فلازم تكون متسطبة:

```
pip install awsgi2
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 13، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوسجي_2_أساس_بدء_ريسبونس` | `awsgi2.base.StartResponse` | دالة |
| `اوسجي_2_أساس_بدء_ريسبونس_بويلد_بودي` | `awsgi2.base.StartResponse.build_body` | دالة |
| `اوسجي_2_أساس_بدء_ريسبونس_ريسبونس` | `awsgi2.base.StartResponse.response` | دالة |
| `اوسجي_2_أساس_بدء_ريسبونس_وس_بيناري_ريسبونس` | `awsgi2.base.StartResponse.use_binary_response` | دالة |
| `اوسجي_2_غلاف_ريسبونس` | `awsgi2.wrapper.response` | دالة |
| `اوسجي_2_وتيليتيس_كلين_مسار_نص` | `awsgi2.utilities.clean_path_string` | دالة |
| `اوسجي_2_وتيليتيس_كونفيرت_ب_64` | `awsgi2.utilities.convert_b64` | دالة |
| `اوسجي_2_وسجينف_ينفيرون` | `awsgi2.wsgienv.environ` | دالة |
| `اوسجي_2_يمبل_بدء_ريسبونس_ELB` | `awsgi2.impl.StartResponseELB` | دالة |
| `اوسجي_2_يمبل_بدء_ريسبونس_ELB_ريسبونس` | `awsgi2.impl.StartResponseELB.response` | دالة |
| `اوسجي_2_يمبل_بدء_ريسبونس_GW` | `awsgi2.impl.StartResponseGW` | دالة |
| `اوسجي_2_يمبل_بدء_ريسبونس_GW_ريسبونس` | `awsgi2.impl.StartResponseGW.response` | دالة |
| `اوسجي_2_يمبل_سيليكت_يمبل` | `awsgi2.impl.select_impl` | دالة |
| `اوسجي_2_غلاف_TYPE_تشيكينج` | `awsgi2.wrapper.TYPE_CHECKING` | ثابت |
| `اوسجي_2_وسجينف_TYPE_تشيكينج` | `awsgi2.wsgienv.TYPE_CHECKING` | ثابت |
| `اوسجي_2_يمبل_TYPE_تشيكينج` | `awsgi2.impl.TYPE_CHECKING` | ثابت |
