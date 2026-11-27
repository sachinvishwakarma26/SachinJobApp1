from django.test import TestCase
from testapp.models import mumbaijobs


class MumbaiJobsTests(TestCase):
    def test_mumbai_jobs_page_renders(self):
        mumbaijobs.objects.create(
            date='2026-11-16',
            company='Example Mumbai Co.',
            title='Engineer',
            eligibility='Any degree',
            address='Mumbai',
            email='jobs@example.com',
            phonenumber=1234567890,
        )
        response = self.client.get('/mumbaijobs/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Mumbai Jobs Information')
        self.assertContains(response, 'Example Mumbai Co.')

    def test_mumbai_jobs_api_list_renders(self):
        create_response = self.client.post(
            '/api/mumbaijobsinfo/',
            {
                'date': '2026-11-16',
                'company': 'Example Mumbai Co.',
                'title': 'Engineer',
                'eligibility': 'Any degree',
                'address': 'Mumbai',
                'email': 'jobs@example.com',
                'phonenumber': 1234567890,
            },
            content_type='application/json',
            HTTP_ACCEPT='application/json',
        )

        self.assertEqual(create_response.status_code, 201)
        response = self.client.get(
            '/api/mumbaijobsinfo/',
            HTTP_ACCEPT='application/json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['company'], 'Example Mumbai Co.')
