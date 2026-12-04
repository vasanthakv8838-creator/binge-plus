#include <iostream>
#include <string>
#include <vector>
struct Title{std::string name;std::string kind;int year;};
int main(){const std::vector<Title> items{{"Beyond the Orbit","Series",2026},{"Monsoon Letters","Movie",2025},{"Wild Earth","Series",2026},{"Midnight Run","Movie",2024}};std::cout<<"Binge+ sample catalogue\n";for(const auto& t:items)std::cout<<" - "<<t.name<<" ("<<t.kind<<", "<<t.year<<")\n";return 0;}
