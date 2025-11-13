import React from 'react'
import { CheckCircle, AlertTriangle, Clock } from 'lucide-react'

const ConfidenceCard = ({ suggestions, priority }) => {
  const getPriorityConfig = (priority) => {
    switch (priority?.toLowerCase()) {
      case 'high':
        return {
          color: 'text-danger-600',
          bgColor: 'bg-danger-50',
          borderColor: 'border-danger-200',
          icon: AlertTriangle,
          label: 'High Priority',
          description: 'Immediate attention required'
        }
      case 'medium':
        return {
          color: 'text-warning-600',
          bgColor: 'bg-warning-50',
          borderColor: 'border-warning-200',
          icon: Clock,
          label: 'Medium Priority',
          description: 'Address within 1-3 months'
        }
      case 'low':
        return {
          color: 'text-success-600',
          bgColor: 'bg-success-50',
          borderColor: 'border-success-200',
          icon: CheckCircle,
          label: 'Low Priority',
          description: 'Monitor and address during maintenance'
        }
      default:
        return {
          color: 'text-gray-600',
          bgColor: 'bg-gray-50',
          borderColor: 'border-gray-200',
          icon: Clock,
          label: 'Unknown Priority',
          description: 'Assessment needed'
        }
    }
  }

  const priorityConfig = getPriorityConfig(priority)
  const PriorityIcon = priorityConfig.icon

  return (
    <div className={`card ${priorityConfig.bgColor} ${priorityConfig.borderColor} border-2`}>
      <div className="flex items-start space-x-4">
        <div className={`p-3 rounded-lg ${priorityConfig.bgColor} ${priorityConfig.borderColor} border`}>
          <PriorityIcon className={`h-6 w-6 ${priorityConfig.color}`} />
        </div>
        
        <div className="flex-1">
          <div className="flex items-center justify-between mb-2">
            <h3 className="text-lg font-semibold text-gray-900">
              Repair Recommendations
            </h3>
            <span className={`inline-flex px-3 py-1 text-sm font-medium rounded-full ${priorityConfig.color} ${priorityConfig.bgColor} border ${priorityConfig.borderColor}`}>
              {priorityConfig.label}
            </span>
          </div>
          
          <p className={`text-sm ${priorityConfig.color} mb-4`}>
            {priorityConfig.description}
          </p>

          {suggestions && suggestions.length > 0 ? (
            <div className="space-y-3">
              {suggestions.map((suggestion, index) => (
                <div key={index} className="flex items-start space-x-3">
                  <div className={`w-6 h-6 rounded-full ${priorityConfig.bgColor} ${priorityConfig.borderColor} border flex items-center justify-center flex-shrink-0 mt-0.5`}>
                    <span className={`text-xs font-medium ${priorityConfig.color}`}>
                      {index + 1}
                    </span>
                  </div>
                  <p className="text-gray-700 text-sm leading-relaxed">
                    {suggestion}
                  </p>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-4">
              <CheckCircle className="h-8 w-8 text-gray-400 mx-auto mb-2" />
              <p className="text-gray-500 text-sm">
                No specific repair suggestions available
              </p>
            </div>
          )}

          {/* Action Timeline */}
          <div className={`mt-6 p-4 rounded-lg ${priorityConfig.bgColor} border ${priorityConfig.borderColor}`}>
            <h4 className="font-medium text-gray-900 mb-2">Recommended Timeline</h4>
            <div className="text-sm text-gray-700">
              {priority === 'high' && (
                <p><strong>Immediate action required</strong> - Address within 1-2 weeks to prevent further damage</p>
              )}
              {priority === 'medium' && (
                <p><strong>Schedule repair soon</strong> - Address within 1-3 months while monitoring condition</p>
              )}
              {priority === 'low' && (
                <p><strong>Plan for maintenance cycle</strong> - Address during next scheduled maintenance (3-6 months)</p>
              )}
              {!priority && (
                <p><strong>Professional assessment needed</strong> - Consult with qualified contractor for timeline</p>
              )}
            </div>
          </div>

          {/* Cost Estimate Hint */}
          <div className="mt-4 text-xs text-gray-500 border-t border-gray-200 pt-3">
            <p>
              <strong>Note:</strong> Early intervention typically costs less than waiting for problems to worsen. 
              Consider getting quotes from multiple contractors for the best value.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default ConfidenceCard
