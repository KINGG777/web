import { Link } from 'react-router-dom';
import { Star, Clock, Award, Users, Loader2 } from 'lucide-react';
import { Button } from '../components/ui/button';
import { Card, CardContent } from '../components/ui/card';
import { restaurantInfo, todaysSpecial, testimonials } from '../mock';
import { useState, useEffect } from 'react';

const Home = () => {
  const [specials, setSpecials] = useState(todaysSpecial);
  const [loadingSpecials, setLoadingSpecials] = useState(true);

  useEffect(() => {
    const fetchSpecials = async () => {
      try {
        const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
        const response = await fetch(`${BACKEND_URL}/api/menu/specials`);
        
        if (!response.ok) {
          throw new Error('Failed to fetch specials');
        }
        
        const data = await response.json();
        if (data && data.length > 0) {
          setSpecials(data);
        }
        setLoadingSpecials(false);
      } catch (err) {
        console.error('Error fetching specials:', err);
        // Keep using mock data as fallback
        setLoadingSpecials(false);
      }
    };

    fetchSpecials();
  }, []);
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="pt-16 bg-gradient-to-br from-[#ECEC75] to-[#e6e67c] min-h-screen flex items-center">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="text-center">
            <h1 className="font-serif text-5xl md:text-7xl font-bold text-black mb-6 animate-fade-in">
              {restaurantInfo.name}
            </h1>
            <p className="text-2xl md:text-3xl text-gray-800 mb-8 font-medium">
              {restaurantInfo.tagline}
            </p>
            <p className="text-lg text-gray-700 max-w-2xl mx-auto mb-12">
              {restaurantInfo.description}
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/contact">
                <Button className="bg-black text-white hover:bg-gray-800 px-8 py-6 text-lg font-semibold rounded-md transition-all duration-200 hover:transform hover:-translate-y-1 hover:shadow-xl">
                  Book a Table
                </Button>
              </Link>
              <Link to="/menu">
                <Button variant="outline" className="border-2 border-black text-black hover:bg-black hover:text-white px-8 py-6 text-lg font-semibold rounded-md transition-all duration-200">
                  View Menu
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
            <Card className="border-none shadow-lg hover:shadow-xl transition-shadow duration-300">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Award className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-lg mb-2">Authentic Taste</h3>
                <p className="text-gray-600 text-sm">Traditional recipes passed down through generations</p>
              </CardContent>
            </Card>

            <Card className="border-none shadow-lg hover:shadow-xl transition-shadow duration-300">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Clock className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-lg mb-2">Fresh Daily</h3>
                <p className="text-gray-600 text-sm">All dishes prepared fresh with quality ingredients</p>
              </CardContent>
            </Card>

            <Card className="border-none shadow-lg hover:shadow-xl transition-shadow duration-300">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Users className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-lg mb-2">Family Friendly</h3>
                <p className="text-gray-600 text-sm">Warm ambiance perfect for families and friends</p>
              </CardContent>
            </Card>

            <Card className="border-none shadow-lg hover:shadow-xl transition-shadow duration-300">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Star className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-lg mb-2">Highly Rated</h3>
                <p className="text-gray-600 text-sm">Loved by locals and visitors alike</p>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Today's Special Section */}
      <section className="py-20 bg-[#ECEC75]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="font-serif text-4xl md:text-5xl font-bold text-center mb-12 text-black">
            Today's Special
          </h2>
          
          {loadingSpecials ? (
            <div className="flex justify-center">
              <Loader2 className="h-8 w-8 animate-spin text-black" />
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8 max-w-4xl mx-auto">
              {specials.map((item) => (
                <Card key={item.id} className="bg-white border-none shadow-lg hover:shadow-xl transition-all duration-300 hover:transform hover:-translate-y-1">
                  <CardContent className="p-6">
                    <h3 className="font-semibold text-2xl mb-2">{item.name}</h3>
                    <p className="text-gray-600 mb-4">{item.description}</p>
                    <div className="flex items-center justify-between">
                      <div>
                        <span className="text-2xl font-bold text-black">₹{item.price}</span>
                        <span className="text-gray-400 line-through ml-2">₹{item.originalPrice}</span>
                      </div>
                      <span className="bg-red-500 text-white px-3 py-1 rounded-full text-sm font-semibold">
                        Special
                      </span>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Testimonials Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="font-serif text-4xl md:text-5xl font-bold text-center mb-12 text-black">
            What Our Customers Say
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {testimonials.map((testimonial) => (
              <Card key={testimonial.id} className="bg-[#e6e67c] border-none shadow-lg hover:shadow-xl transition-shadow duration-300">
                <CardContent className="p-6">
                  <div className="flex mb-3">
                    {[...Array(testimonial.rating)].map((_, i) => (
                      <Star key={i} className="h-5 w-5 fill-black text-black" />
                    ))}
                  </div>
                  <p className="text-gray-800 mb-4 italic">"{testimonial.comment}"</p>
                  <div className="flex justify-between items-center">
                    <p className="font-semibold text-black">{testimonial.name}</p>
                    <p className="text-sm text-gray-600">{testimonial.date}</p>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 bg-black text-white">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <h2 className="font-serif text-4xl md:text-5xl font-bold mb-6">
            Ready to Experience Authentic Flavors?
          </h2>
          <p className="text-xl mb-8 text-gray-300">
            Book your table now and enjoy a memorable dining experience
          </p>
          <Link to="/contact">
            <Button className="bg-[#ECEC75] text-black hover:bg-[#e6e67c] px-8 py-6 text-lg font-semibold rounded-md transition-all duration-200 hover:transform hover:-translate-y-1 hover:shadow-xl">
              Book a Table Now
            </Button>
          </Link>
        </div>
      </section>
    </div>
  );
};

export default Home;