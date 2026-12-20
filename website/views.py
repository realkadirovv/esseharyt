from django.shortcuts import render


def home(request):
    context = {
        'company': {
            'name': 'ESSE',
            'tagline': 'Reliable Construction Materials Built for Turkmenistan',
            'description': (
                'Esse supplies durable, quality-tested construction materials '
                'engineered for residential, commercial, and infrastructure projects '
                'across Turkmenistan.'
            ),
            'location': 'Ashgabat, Turkmenistan',
            'phone': '+993 12 00 00 00',
            'email': 'info@esseharyt.com',
        },
        'products': [
            {
                'code': '01',
                'name': 'Product One',
                'category': 'Construction Material',
                'summary': (
                    'High-strength construction solution designed for durability '
                    'and consistent performance in demanding climates.'
                ),
                'specs': [
                    'Quality standard: ISO / Local Certified',
                    'Packaging: Bulk or standard pallets',
                    'Availability: Direct wholesale supply',
                ],
                'image': None,
            },
            {
                'code': '02',
                'name': 'Product Two',
                'category': 'Construction Material',
                'summary': (
                    'Engineered for fast application, reliable bonding, and '
                    'long-lasting structural protection.'
                ),
                'specs': [
                    'Application: Residential & commercial builds',
                    'Packaging: Moisture-resistant bags / units',
                    'Availability: Ready for nationwide delivery',
                ],
                'image': None,
            },
        ],
    }
    return render(request, 'website/home.html', context)
