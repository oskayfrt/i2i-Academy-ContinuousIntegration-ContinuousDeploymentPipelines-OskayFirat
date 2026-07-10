# Continuous Integration & Continuous Deployment Pipelines

Bu proje Python, pytest, Selenium ve GitHub Actions kullanarak basit bir CI/CD pipeline yapısını göstermektedir.

## Proje Kapsamı

- Vergi dahil telecom servis ücretini hesaplayan bir Python fonksiyonu.
- Python fonksiyonu için bir adet pytest unit test.
- Public bir web sayfasının doğru yüklendiğini kontrol eden bir adet headless Selenium UI test.
- Her push işleminde çalışan bir GitHub Actions workflow.
- Sadece iki test de başarılı olduktan sonra çalışan deployment simülasyon mesajı.

## Teorik Bilgi

Unit test, tek bir fonksiyon gibi küçük bir kod parçasının doğru çalışıp çalışmadığını kontrol ederken Selenium UI test, web sayfasının tarayıcı üzerinden kullanıcı bakış açısıyla doğru çalışıp çalışmadığını kontrol eder. Bu iki test türünü CI/CD pipeline içinde otomatikleştirmek, kod production ortamına gitmeden önce hem mantıksal hataları hem de kullanıcı arayüzüyle ilgili problemleri yakalamaya yardımcı olur. GitHub Actions gibi cloud runner ortamlarında normal bir grafik arayüz bulunmadığı için Selenium testlerinin headless modda çalıştırılması gerekir. Headless mod, tarayıcının görünür bir pencere açmadan çalışmasını sağlar. Bu sayede deployment süreci daha güvenli, tekrarlanabilir ve otomatik hale gelir.

## Yerelde Çalıştırma

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

## CI/CD

Workflow dosyası `.github/workflows/ci-cd.yml` konumundadır ve her push işleminde otomatik olarak çalışır.
