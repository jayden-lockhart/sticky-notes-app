from django.test import TestCase
from django.urls import reverse
from .models import Post, Author

# Create your tests here.


class PostModelTest(TestCase):
    def setUp(self):
        # author object
        author = Author.objects.create(name='Test author')
        # post object for testing
        Post.objects.create(title='Test post',
                            content='This is a test post', author=author)

    def test_post_title(self):
        # test that a post object has the correct title
        post = Post.objects.get(id=1)
        self.assertEqual(post.title, 'Test post')

    def test_post_content(self):
        # test that a post has the correct content
        post = Post.objects.get(id=1)
        self.assertEqual(post.content, 'This is a test post')


class PostViewTest(TestCase):
    def setUp(self):
        # author object
        author = Author.objects.create(name='Test author')
        # post object for testing
        Post.objects.create(
            title='Test post', content='This is a test post', author=author)

    def test_post_list_view(self):
        # test post list view
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'post.title')

    def test_post_detail_view(self):
        post = Post.objects.get(id=1)
        response = self.client.get(
            reverse('post_details', args=[str(post.id)]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test post')
        self.assertContains(response, 'This is a test post')
