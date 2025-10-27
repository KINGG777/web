import { Heart, Users, Award, Utensils } from 'lucide-react';
import { Card, CardContent } from '../components/ui/card';
import { restaurantInfo } from '../mock';

const About = () => {
  return (
    <div className="min-h-screen pt-16">
      {/* Hero Section */}
      <section className="bg-[#ECEC75] py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h1 className="font-serif text-5xl md:text-6xl font-bold text-center mb-6 text-black">
            About Us
          </h1>
          <p className="text-xl text-center text-gray-800 max-w-3xl mx-auto">
            Discover the story behind our passion for authentic Odia cuisine
          </p>
        </div>
      </section>

      {/* Story Section */}
      <section className="py-20 bg-white">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-12">
            <h2 className="font-serif text-4xl font-bold mb-6 text-black">Our Story</h2>
          </div>
          <p className="text-lg text-gray-700 leading-relaxed mb-8">
            {restaurantInfo.story}
          </p>
          <p className="text-lg text-gray-700 leading-relaxed">
            Our menu features a carefully curated selection of Odia delicacies alongside popular Indian and Indo-Chinese favorites. 
            Each dish is prepared with the finest ingredients and utmost care, ensuring that every bite tells a story of tradition and taste. 
            We believe food is not just sustenance—it's an expression of love, culture, and community.
          </p>
        </div>
      </section>

      {/* Values Section */}
      <section className="py-20 bg-[#ECEC75]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="font-serif text-4xl font-bold text-center mb-12 text-black">
            What We Stand For
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
            <Card className="bg-white border-none shadow-lg hover:shadow-xl transition-all duration-300 hover:transform hover:-translate-y-1">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Heart className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-xl mb-3">Passion</h3>
                <p className="text-gray-600">
                  Every dish is prepared with love and dedication to preserve authentic flavors
                </p>
              </CardContent>
            </Card>

            <Card className="bg-white border-none shadow-lg hover:shadow-xl transition-all duration-300 hover:transform hover:-translate-y-1">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Award className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-xl mb-3">Quality</h3>
                <p className="text-gray-600">
                  We use only the freshest ingredients and maintain highest standards of hygiene
                </p>
              </CardContent>
            </Card>

            <Card className="bg-white border-none shadow-lg hover:shadow-xl transition-all duration-300 hover:transform hover:-translate-y-1">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Users className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-xl mb-3">Community</h3>
                <p className="text-gray-600">
                  We're more than a restaurant—we're a gathering place for families and friends
                </p>
              </CardContent>
            </Card>

            <Card className="bg-white border-none shadow-lg hover:shadow-xl transition-all duration-300 hover:transform hover:-translate-y-1">
              <CardContent className="pt-6 text-center">
                <div className="bg-[#ECEC75] w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                  <Utensils className="h-8 w-8 text-black" />
                </div>
                <h3 className="font-semibold text-xl mb-3">Tradition</h3>
                <p className="text-gray-600">
                  Honoring age-old recipes while embracing modern culinary techniques
                </p>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Why Choose Us */}
      <section className="py-20 bg-white">
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="font-serif text-4xl font-bold text-center mb-12 text-black">
            Why Choose Maa Samaleswari?
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="flex space-x-4">
              <div className="flex-shrink-0">
                <div className="bg-[#ECEC75] w-12 h-12 rounded-full flex items-center justify-center">
                  <span className="text-black font-bold text-xl">1</span>
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-xl mb-2">Authentic Odia Cuisine</h3>
                <p className="text-gray-600">
                  Experience rare and authentic Odia dishes that are hard to find elsewhere, prepared using traditional methods.
                </p>
              </div>
            </div>

            <div className="flex space-x-4">
              <div className="flex-shrink-0">
                <div className="bg-[#ECEC75] w-12 h-12 rounded-full flex items-center justify-center">
                  <span className="text-black font-bold text-xl">2</span>
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-xl mb-2">Family Recipes</h3>
                <p className="text-gray-600">
                  Our recipes have been in the family for generations, ensuring authentic taste in every dish.
                </p>
              </div>
            </div>

            <div className="flex space-x-4">
              <div className="flex-shrink-0">
                <div className="bg-[#ECEC75] w-12 h-12 rounded-full flex items-center justify-center">
                  <span className="text-black font-bold text-xl">3</span>
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-xl mb-2">Warm Hospitality</h3>
                <p className="text-gray-600">
                  Our friendly staff treats every guest like family, making your dining experience memorable.
                </p>
              </div>
            </div>

            <div className="flex space-x-4">
              <div className="flex-shrink-0">
                <div className="bg-[#ECEC75] w-12 h-12 rounded-full flex items-center justify-center">
                  <span className="text-black font-bold text-xl">4</span>
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-xl mb-2">Affordable Prices</h3>
                <p className="text-gray-600">
                  Enjoy premium quality food at prices that won't break the bank. Great value for money.
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default About;