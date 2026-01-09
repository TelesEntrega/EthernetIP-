#ifndef CONFIG_READER_H
#define CONFIG_READER_H

#include <string>
#include <fstream>
#include <sstream>
#include <map>
#include <iostream>

class ConfigReader {
private:
    std::map<std::string, std::string> config;
    
    std::string trim(const std::string& str) {
        size_t first = str.find_first_not_of(" \t\r\n");
        if (first == std::string::npos) return "";
        size_t last = str.find_last_not_of(" \t\r\n");
        return str.substr(first, (last - first + 1));
    }
    
public:
    bool loadFromFile(const std::string& filename) {
        std::ifstream file(filename);
        if (!file.is_open()) {
            std::cerr << "[Config] Failed to open: " << filename << std::endl;
            return false;
        }
        
        std::string line;
        while (std::getline(file, line)) {
            line = trim(line);
            
            // Skip empty lines and comments
            if (line.empty() || line[0] == '#') continue;
            
            // Parse KEY=VALUE
            size_t pos = line.find('=');
            if (pos != std::string::npos) {
                std::string key = trim(line.substr(0, pos));
                std::string value = trim(line.substr(pos + 1));
                config[key] = value;
            }
        }
        
        file.close();
        std::cout << "[Config] Loaded " << config.size() << " settings from " << filename << std::endl;
        return true;
    }
    
    std::string get(const std::string& key, const std::string& defaultValue = "") {
        auto it = config.find(key);
        if (it != config.end()) {
            return it->second;
        }
        return defaultValue;
    }
    
    int getInt(const std::string& key, int defaultValue = 0) {
        std::string value = get(key);
        if (value.empty()) return defaultValue;
        
        try {
            return std::stoi(value);
        } catch (...) {
            return defaultValue;
        }
    }
    
    void printAll() {
        std::cout << "[Config] Current settings:" << std::endl;
        for (const auto& pair : config) {
            std::cout << "  " << pair.first << " = " << pair.second << std::endl;
        }
    }
};

#endif // CONFIG_READER_H
