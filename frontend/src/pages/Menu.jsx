import { useState, useEffect } from 'react';
import { Tabs, TabsList, TabsTrigger, TabsContent } from '../components/ui/tabs';
import { Card, CardContent } from '../components/ui/card';
import { menuItems } from '../mock';
import { UtensilsCrossed, Loader2 } from 'lucide-react';

const Menu = () => {
  const [activeTab, setActiveTab] = useState('breakfast');
  const [menuData, setMenuData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const categoryNames = {
    breakfast: 'Breakfast',
    lunch: 'Lunch',
    dinner: 'Dinner',
    fastFood: 'Fast Food',
  };

  useEffect(() => {
    const fetchMenu = async () => {
      try {
        const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
        const response = await fetch(`${BACKEND_URL}/api/menu`);
        
        if (!response.ok) {
          throw new Error('Failed to fetch menu');
        }
        
        const data = await response.json();
        setMenuData(data);
        setLoading(false);
      } catch (err) {
        console.error('Error fetching menu:', err);
        setError(err.message);
        // Fallback to mock data
        setMenuData(menuItems);
        setLoading(false);
      }
    };

    fetchMenu();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen pt-16 flex items-center justify-center">
        <div className="text-center">
          <Loader2 className="h-12 w-12 animate-spin mx-auto mb-4 text-black" />
          <p className="text-lg text-gray-600">Loading menu...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen pt-16">
      {/* Hero Section */}
      <section className="bg-[#ECEC75] py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-center mb-6">
            <UtensilsCrossed className="h-16 w-16 text-black" />
          </div>
          <h1 className="font-serif text-5xl md:text-6xl font-bold text-center mb-6 text-black">
            Our Menu
          </h1>
          <p className="text-xl text-center text-gray-800 max-w-3xl mx-auto">
            Explore our delicious selection of authentic Odia and Indian cuisine
          </p>
        </div>
      </section>

      {/* Menu Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          {error && (
            <div className="mb-6 p-4 bg-yellow-50 border border-yellow-200 rounded-md">
              <p className="text-yellow-800">Using cached menu. Unable to fetch latest menu from server.</p>
            </div>
          )}
          
          <Tabs defaultValue="breakfast" className="w-full" onValueChange={setActiveTab}>
            <TabsList className="grid w-full grid-cols-2 md:grid-cols-4 mb-12 h-auto bg-[#ECEC75] p-2 rounded-lg">
              {Object.keys(menuData || {}).map((category) => (
                <TabsTrigger
                  key={category}
                  value={category}
                  className="font-semibold text-base py-3 data-[state=active]:bg-black data-[state=active]:text-white transition-all duration-200"
                >
                  {categoryNames[category]}
                </TabsTrigger>
              ))}
            </TabsList>

            {Object.entries(menuData || {}).map(([category, items]) => (
              <TabsContent key={category} value={category}>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {items.map((item) => (
                    <Card
                      key={item.id}
                      className="border border-gray-200 hover:shadow-lg transition-all duration-300 hover:transform hover:-translate-y-1"
                    >
                      <CardContent className="p-6">
                        <h3 className="font-semibold text-xl mb-2 text-black">{item.name}</h3>
                        <p className="text-gray-600 text-sm mb-4 min-h-[40px]">{item.description}</p>
                        <div className="flex justify-between items-center">
                          <span className="text-2xl font-bold text-black">₹{item.price}</span>
                          <button className="bg-black text-white px-4 py-2 rounded-md font-medium hover:bg-gray-800 transition-colors duration-200">
                            Add to Order
                          </button>
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>
            ))}
          </Tabs>
        </div>
      </section>

      {/* Note Section */}
      <section className="py-12 bg-[#ECEC75]">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <p className="text-lg text-gray-800">
            <span className="font-semibold">Note:</span> Prices are subject to change. GST applicable as per government norms.
          </p>
          <p className="text-gray-700 mt-2">
            For bulk orders or special requests, please contact us directly.
          </p>
        </div>
      </section>
    </div>
  );
};

export default Menu;