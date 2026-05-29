import requests
from bs4 import BeautifulSoup
import json
import pycountry_convert as pc

def scrape_population():
    url = "https://www.worldometers.info/world-population/population-by-country/"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    rows = table.find_all("tr")

    population_countries = []

    for row in rows[1:]:
        
        columns = row.find_all("td")
        
        country_name = columns[1].text.strip()
        population_text = columns[2].text.strip()
        
        
        population_number = population_text.replace(",", "")
        population_number = int(population_number)
        
        country_info = {
            "country": country_name,
            "population": population_number
        }
        
        population_countries.append(country_info)   
    return population_countries
    
def scrape_gdp():
    
    gdp_url = "https://www.worldometers.info/gdp/gdp-by-country/"

    response = requests.get(gdp_url)
    
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    rows = table.find_all("tr")
    
    gdp_countries = []
    
    for row in rows[1:]:
        columns = row.find_all("td")
        
        country_name = columns[1].text.strip()
        gdp_text = columns[3].text.strip()
        
        gdp_number = gdp_text.replace(",", "")
        gdp_number = gdp_number.replace("$", "")
        gdp_number = int(gdp_number)
        
        country_info = {
            "country": country_name,
            "gdp": gdp_number
        }
        
        gdp_countries.append(country_info)   
    return gdp_countries

def get_continent(country_name):
    try:
        country_code = pc.country_name_to_country_alpha2(country_name)
        continent_code = pc.country_alpha2_to_continent_code(country_code)

        continents = {
            "AF": "Africa",
            "AS": "Asia",
            "EU": "Europe",
            "NA": "North America",
            "SA": "South America",
            "OC": "Oceania",
            "AN": "Antarctica"
        }
        return continents[continent_code]
    
    except:
        return None

def combine_data(population_countries, gdp_countries):
    final_countries = []
    
    for population_country in population_countries:
        country_name = population_country["country"]
        
        country_info = {
            "country": country_name,
            "population": population_country["population"],
            "gdp": None,
            "continent": get_continent(country_name) 
        }
        
        for gdp_country in gdp_countries: 
            if gdp_country["country"] == country_name:
                country_info["gdp"] = gdp_country["gdp"]
                
        final_countries.append(country_info)         
    return final_countries  

population_data = scrape_population()
gdp_data = scrape_gdp()

all_countries = combine_data(population_data, gdp_data)  

with open("countries.json", "w") as file:
    json.dump(all_countries, file, indent=4)
    
def get_country_attribute(countries, country_name, attribute):
    for country in countries:
        if country["country"].lower() == country_name.lower():
            if attribute in country:
                return country[attribute]
            else:
                return None
    return None

def group_country_by_continent(continent):
    countries_in_continent = []
    
    for country in all_countries:
        if country["continent"] is not None:
            if country["continent"].lower() == continent.lower():
                countries_in_continent.append(country["country"])           
    return countries_in_continent

def total_gdp_and_population(continent):
    total_population = 0
    total_gdp = 0
    
    for country in all_countries:
        if country["continent"] is not None:
            if country["continent"].lower() == continent.lower():
                total_population += country["population"]
                if country["gdp"] is not None:
                    total_gdp += country["gdp"]
    return total_population, total_gdp

def average_population_and_gdp_per_continent(continent):
    total_population, total_gdp = total_gdp_and_population(continent)
    total_countries = 0
    
    for country in all_countries:
        if country["continent"] is not None:
            if country["continent"].lower() == continent.lower():
                total_countries += 1
    if total_countries == 0:
        return 0,0
    
    average_population = total_population / total_countries
    average_gdp = total_gdp / total_countries
    return average_population, average_gdp

def sort_countries_by_attribute(attribute, continent=None):
    sorted_countries = []
    
    for country in all_countries:
        if attribute in country:
            if type(country[attribute]) == int:
                if continent is None:
                    sorted_countries.append(country)
                else:
                    if country["continent"] is not None:
                        if country["continent"].lower() == continent.lower():
                            sorted_countries.append(country)
    
    sorted_countries = sorted(sorted_countries, key=lambda country: country[attribute], reverse=True)
    return sorted_countries

def top5_by_attribute(attribute, continent=None):
    sorted_countries = sort_countries_by_attribute(attribute, continent)
    return sorted_countries[:5]

def filter_countries_by_population(min_population=None, max_population=None):
    filtered_countries = []
    
    for country in all_countries:
        population = country["population"]
        
        if min_population is not None and population < min_population:
            continue
        if max_population is not None and population > max_population:
            continue
        
        filtered_countries.append(country)     
    return filtered_countries
    
def high_population_low_gdp(min_population, max_gdp):
    result = []
    
    for country in all_countries:
        if country["gdp"] is not None:
            if country["population"] >= min_population and country["gdp"] <= max_gdp:
                result.append(country)
                
    return result


#part 2 
print(get_country_attribute(all_countries, "Germany", "population")) 
print(get_country_attribute(all_countries, "Germany", "gdp")) 

print(group_country_by_continent("Europe")) 

print(total_gdp_and_population("Europe")) 

print(average_population_and_gdp_per_continent("Europe")) 


#part3
print(top5_by_attribute("population")) 

print(top5_by_attribute("gdp")) 

print(top5_by_attribute("gdp", "Asia")) 

print(filter_countries_by_population(min_population=100000000)) 
print(filter_countries_by_population(max_population=10000000)) 
print(filter_countries_by_population(min_population=10000000, max_population=50000000)) 


#bonus
print(high_population_low_gdp(100000000, 500000000000))